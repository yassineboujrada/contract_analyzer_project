import streamlit as st
import json
from pdf_extractor import extract_text_from_pdf
from manager_agent import ManagerAgent
import tempfile
import os

# Configuration de la page
st.set_page_config(
    page_title="AI Contract Reviewer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS personnalisé pour un style sombre et professionnel
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    
    .stApp {
        background-color: #0e1117;
    }
    
    .title {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        color: #fafafa;
    }
    
    .subtitle {
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 3rem;
        color: #a0a0a0;
    }
    
    .section-header {
        font-size: 2rem;
        font-weight: bold;
        margin-top: 2rem;
        margin-bottom: 1rem;
        color: #fafafa;
    }
    
    .executive-summary {
        background-color: #1e1e1e;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        border-left: 4px solid #4CAF50;
    }
    
    .legal-context {
        background-color: #1e1e1e;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        border-left: 4px solid #2196F3;
    }
    
    .negotiation-points {
        background-color: #1e1e1e;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        border-left: 4px solid #FF9800;
    }
    
    .risk-score {
        background-color: #1e1e1e;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .risk-high {
        border-left: 4px solid #f44336;
    }
    
    .risk-medium {
        border-left: 4px solid #ff9800;
    }
    
    .risk-low {
        border-left: 4px solid #4caf50;
    }
    
    .clause-item {
        background-color: #2a2a2a;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 5px;
        border-left: 3px solid #666;
    }
    
    .clause-title {
        font-weight: bold;
        color: #fafafa;
        margin-bottom: 0.5rem;
    }
    
    .clause-content {
        color: #d0d0d0;
        font-style: italic;
        margin-bottom: 0.5rem;
    }
    
    .clause-issue {
        color: #ff6b6b;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

def display_executive_summary(final_report):
    """Affiche le résumé exécutif"""
    st.markdown('<div class="section-header">Executive Summary</div>', unsafe_allow_html=True)
    
    if "error" in final_report:
        st.error(f"Erreur dans l'analyse: {final_report['error']}")
        return
    
    summary_text = final_report.get("resume_executif", "Aucun résumé disponible")
    
    st.markdown(f"""
    <div class="executive-summary">
        {summary_text}
    </div>
    """, unsafe_allow_html=True)

def display_legal_context(legal_analysis):
    """Affiche le contexte légal avec les clauses citées"""
    st.markdown('<div class="section-header">Legal Context</div>', unsafe_allow_html=True)
    st.markdown('<div style="color: #a0a0a0; margin-bottom: 1rem;">(Quoted clauses are used for evidence)</div>', unsafe_allow_html=True)
    
    if "error" in legal_analysis:
        st.error(f"Erreur dans l'analyse légale: {legal_analysis['error']}")
        return
    
    st.markdown('<div class="legal-context">', unsafe_allow_html=True)
    
    # Affichage des risques juridiques
    risques = legal_analysis.get("risques_juridiques", [])
    if risques:
        st.markdown("**• Termination Rights**")
        for i, risque in enumerate(risques[:2]):  # Limiter à 2 pour l'exemple
            st.markdown(f"""
            <div class="clause-item">
                <div class="clause-content">Clause: "{risque}"</div>
                <div class="clause-issue">Issue: Potential power imbalance due to the limitation of the Contractor's remedies.</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Affichage des clauses problématiques
    clauses_prob = legal_analysis.get("clauses_problematiques", [])
    if clauses_prob:
        st.markdown("**• Compensation Ambiguities**")
        for i, clause in enumerate(clauses_prob[:2]):  # Limiter à 2 pour l'exemple
            st.markdown(f"""
            <div class="clause-item">
                <div class="clause-content">Clause: "{clause}"</div>
                <div class="clause-issue">Issue: Open terms in compensation could lead to disputes.</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def display_negotiation_points(negotiation_analysis):
    """Affiche les points de négociation"""
    st.markdown('<div class="section-header">Negotiation Strategy</div>', unsafe_allow_html=True)
    
    if "error" in negotiation_analysis:
        st.error(f"Erreur dans l'analyse de négociation: {negotiation_analysis['error']}")
        return
    
    st.markdown('<div class="negotiation-points">', unsafe_allow_html=True)
    
    # Points faibles
    points_faibles = negotiation_analysis.get("points_faibles", [])
    if points_faibles:
        st.markdown("**• Key Weaknesses**")
        for point in points_faibles[:3]:  # Limiter à 3
            st.markdown(f"- {point}")
    
    # Opportunités d'amélioration
    opportunites = negotiation_analysis.get("opportunites_amelioration", [])
    if opportunites:
        st.markdown("**• Improvement Opportunities**")
        for opp in opportunites[:3]:  # Limiter à 3
            st.markdown(f"- {opp}")
    
    # Priorités de négociation
    priorites = negotiation_analysis.get("priorites_negociation", [])
    if priorites:
        st.markdown("**• Negotiation Priorities**")
        for priorite in priorites[:3]:  # Limiter à 3
            st.markdown(f"- {priorite}")
    
    st.markdown('</div>', unsafe_allow_html=True)

def display_risk_score(final_report):
    """Affiche le score de risque"""
    if "error" in final_report:
        return
    
    score = final_report.get("score_risque", 5)
    
    if score >= 7:
        risk_class = "risk-high"
        risk_text = "HIGH RISK"
        risk_color = "#f44336"
    elif score >= 4:
        risk_class = "risk-medium"
        risk_text = "MEDIUM RISK"
        risk_color = "#ff9800"
    else:
        risk_class = "risk-low"
        risk_text = "LOW RISK"
        risk_color = "#4caf50"
    
    st.markdown(f"""
    <div class="risk-score {risk_class}">
        <h3 style="color: {risk_color}; margin: 0;">Risk Score: {score}/10</h3>
        <p style="color: {risk_color}; margin: 0.5rem 0 0 0; font-weight: bold;">{risk_text}</p>
    </div>
    """, unsafe_allow_html=True)

def main():
    # Titre principal
    st.markdown('<div class="title">AI Contract Reviewer</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Here is a comprehensive analysis based on the contract evaluation from different perspectives: legal context, structure, and negotiation strategies. Each aspect is carefully integrated to provide a cohesive overview of the agreement.</div>', unsafe_allow_html=True)
    
    # Interface d'upload
    uploaded_file = st.file_uploader(
        "Upload your contract (PDF format)",
        type=['pdf'],
        help="Upload a PDF contract for analysis"
    )
    
    if uploaded_file is not None:
        # Sauvegarder le fichier temporairement
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_file_path = tmp_file.name
        
        try:
            # Extraire le texte du PDF
            with st.spinner("Extraction du texte du contrat..."):
                contract_text = extract_text_from_pdf(tmp_file_path)
            
            if not contract_text:
                st.error("Impossible d'extraire le texte du PDF. Veuillez vérifier que le fichier est lisible.")
                return
            
            # Analyser le contrat
            with st.spinner("Analyse du contrat en cours... Cela peut prendre quelques minutes."):
                manager = ManagerAgent()
                results = manager.analyze_contract(contract_text)
            
            # Afficher les résultats
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Résumé exécutif
                display_executive_summary(results["final_report"])
                
                # Contexte légal
                display_legal_context(results["legal_analysis"])
                
                # Points de négociation
                display_negotiation_points(results["negotiation_analysis"])
            
            with col2:
                # Score de risque
                display_risk_score(results["final_report"])
                
                # Informations supplémentaires
                st.markdown("### Analysis Details")
                st.info(f"Contract analyzed: {len(contract_text)} characters")
                st.info(f"Analysis completed at: {results['execution_log'][-1]['timestamp'] if results['execution_log'] else 'N/A'}")
                
                # Bouton de téléchargement des résultats complets
                results_json = json.dumps(results, indent=2, ensure_ascii=False)
                st.download_button(
                    label="Download Full Analysis (JSON)",
                    data=results_json,
                    file_name="contract_analysis.json",
                    mime="application/json"
                )
        
        finally:
            # Nettoyer le fichier temporaire
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
    
    else:
        # Message d'instruction
        st.info("👆 Upload a PDF contract to start the analysis")

if __name__ == "__main__":
    main()

