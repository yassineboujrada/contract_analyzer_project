from pdf_extractor import extract_text_from_pdf
from manager_agent import ManagerAgent
import json
import os

def test_with_real_contract():
    # Extraire le texte du PDF
    pdf_path = os.getcwd()+"/upload/ServicesAgreementSample.pdf"
    contract_text = extract_text_from_pdf(pdf_path)
    
    if not contract_text:
        print("Erreur: Impossible d'extraire le texte du PDF")
        return
    
    print(f"Texte extrait du contrat ({len(contract_text)} caractères)")
    print("=" * 50)
    
    # Analyser le contrat avec le système multi-agents
    manager = ManagerAgent()
    results = manager.analyze_contract(contract_text)
    
    # Sauvegarder les résultats
    with open("contract_analysis_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print("\n" + "=" * 50)
    print("RÉSULTATS DE L'ANALYSE")
    print("=" * 50)
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_with_real_contract()

