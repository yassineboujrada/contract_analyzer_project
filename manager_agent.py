

import os
import json
from datetime import datetime
from dotenv import load_dotenv
import google.generativeai as genai # Changed from openai
import time # Keep time for retries

# Assuming these are in the same directory and have been updated to use google.generativeai
from contract_structure_agent import ContractStructureAgent
from legal_framework_agent import LegalFrameworkAgent
from negotiation_agent import NegotiationAgent

load_dotenv()

class ManagerAgent:
    def __init__(self):
        # Configure the Google Generative AI client globally
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY")) # Ensure this is GOOGLE_API_KEY

        # Initialize sub-agents (they should now correctly use genai internally)
        self.structure_agent = ContractStructureAgent()
        self.legal_agent = LegalFrameworkAgent()
        self.negotiation_agent = NegotiationAgent()
        self.execution_log = []

    def log_execution(self, agent_name: str, input_data: str, output_data: str):
        """Enregistre l'exécution d'un agent pour la traçabilité"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent_name,
            "input": input_data[:200] + "..." if isinstance(input_data, str) and len(input_data) > 200 else str(input_data),
            "output": output_data[:500] + "..." if isinstance(output_data, str) and len(output_data) > 500 else str(output_data)
        }
        self.execution_log.append(log_entry)

    def _clean_json_string(self, json_input) -> str:
        """Extrait la partie JSON d'une chaîne, même si elle contient du texte supplémentaire ou des blocs de code markdown."""
        if isinstance(json_input, dict):
            return json.dumps(json_input) # Already a dict, convert to string for consistent processing
        
        s = str(json_input).strip()
        
        # Supprimer les blocs de code markdown s'ils existent
        if s.startswith("```json") and s.endswith("```"):
            s = s[7:-3].strip()
        
        # Trouver le premier et le dernier accolade pour isoler le JSON
        first_brace = s.find("{")
        last_brace = s.rfind("}")
        
        if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
            return s[first_brace : last_brace + 1]
        
        return s # Retourne la chaîne originale si le JSON n'est pas trouvé

    def analyze_contract(self, contract_text: str) -> dict:
        """Orchestrer l'analyse complète du contrat par tous les agents"""
        
        print("🔍 Début de l'analyse du contrat...")
        
        # Étape 1: Analyse de la structure
        print("📋 Analyse de la structure du contrat...")
        # Note: structure_agent already handles its own API call and JSON parsing
        structure_data = self.structure_agent.analyze_contract_structure(contract_text)
        self.log_execution("ContractStructureAgent", contract_text, str(structure_data))
        
        # Étape 2: Analyse du cadre légal
        print("⚖️ Analyse du cadre légal...")
        # Note: legal_agent already handles its own API call and JSON parsing
        legal_data = self.legal_agent.analyze_legal_compliance(contract_text, structure_data)
        self.log_execution("LegalFrameworkAgent", contract_text, str(legal_data))
        
        # Étape 3: Analyse de négociation
        print("🤝 Analyse des points de négociation...")
        # Note: negotiation_agent already handles its own API call and JSON parsing
        negotiation_data = self.negotiation_agent.analyze_negotiation_points(contract_text, structure_data, legal_data)
        self.log_execution("NegotiationAgent", contract_text, str(negotiation_data))
        
        # Étape 4: Synthèse finale
        print("📊 Synthèse des résultats...")
        final_report = self.synthesize_results(structure_data, legal_data, negotiation_data)
        
        return {
            "structure_analysis": structure_data,
            "legal_analysis": legal_data,
            "negotiation_analysis": negotiation_data,
            "final_report": final_report,
            "execution_log": self.execution_log
        }

    def synthesize_results(self, structure_data: dict, legal_data: dict, negotiation_data: dict) -> dict:
        """Synthétiser les résultats de tous les agents en un rapport final"""
        
        synthesis_prompt = f"""
        En tant qu'agent gestionnaire, votre tâche est de synthétiser les analyses de trois agents spécialisés en un rapport final cohérent et actionnable.

        Analyse de structure :
        {json.dumps(structure_data, indent=2)}

        Analyse légale :
        {json.dumps(legal_data, indent=2)}

        Analyse de négociation :
        {json.dumps(negotiation_data, indent=2)}

        Créez un rapport de synthèse qui inclut :
        1. Un résumé exécutif des problèmes principaux identifiés
        2. Une priorisation des risques et opportunités
        3. Des recommandations d'actions concrètes
        4. Une évaluation globale du contrat (score de risque de 1 à 10)

        Retournez votre synthèse sous forme de dictionnaire JSON avec les sections suivantes :
        - "resume_executif" : résumé des problèmes principaux
        - "priorites" : liste des priorités par ordre d'importance
        - "recommandations_actions" : liste des actions recommandées
        - "score_risque" : score de 1 à 10 (10 = très risqué)
        - "conclusion" : conclusion générale sur le contrat
        """
        
        retries = 3
        for i in range(retries):
            try:
                model = genai.GenerativeModel('gemini-1.5-flash') # Use a valid Gemini model
                response = model.generate_content(synthesis_prompt) # Correct API call
                
                synthesis_raw_result = response.text.strip() # Access response text
                synthesis_result_cleaned = self._clean_json_string(synthesis_raw_result)
                return json.loads(synthesis_result_cleaned)
            except json.JSONDecodeError as e:
                print(f"Erreur de décodage JSON (synthèse, tentative {i+1}/{retries}): {e}. Réponse brute: {synthesis_raw_result}")
                if i < retries - 1:
                    time.sleep(2)
                else:
                    return {"error": f"Erreur de décodage JSON après {retries} tentatives: {e}", "raw_response": synthesis_raw_result, "cleaned_response_attempt": synthesis_result_cleaned}
            except Exception as e:
                print(f"Erreur inattendue (synthèse, tentative {i+1}/{retries}): {e}")
                if i < retries - 1:
                    time.sleep(2)
                else:
                    return {"error": f"Erreur lors de la synthèse : {str(e)}"}
        return {"error": "Échec de la synthèse après plusieurs tentatives."}


if __name__ == '__main__':
    # Exemple d'utilisation
    sample_contract = """
    SERVICES AGREEMENT
    THIS SERVICES AGREEMENT ("Agreement") is made and entered into the
    most recent day and year set forth below by and between ABC Corp. (the
    "Principal"), whose mailing address is 123 Main St, and XYZ Ltd. (the
    "Contractor"), whose mailing address is 456 Oak Ave. 

    1. Scope of Services. The Contractor agrees to provide services related to the
    following scope of services: Software Development.

    2. Compensation. The Principal agrees to pay the Contractor $10,000.

    3. Termination. Either party may terminate this agreement with 30 days notice.
    """
    
    manager = ManagerAgent()
    results = manager.analyze_contract(sample_contract)
    print(json.dumps(results, indent=2))
