
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai
import time

load_dotenv()

class ContractStructureAgent:
    def __init__(self):
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

    def _extract_json_from_response(self, text_input) -> str:
        """
        Extracts the JSON part from a string, even if it contains
        additional text or markdown code blocks.
        """
        s = str(text_input).strip()
        
        # Remove markdown code blocks if they exist
        if s.startswith("```json") and s.endswith("```"):
            s = s[7:-3].strip()
        
        # Find the first and last brace to isolate the JSON
        first_brace = s.find("{")
        last_brace = s.rfind("}")
        
        if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
            return s[first_brace : last_brace + 1]
        
        return s # Return original string if JSON structure not found

    def analyze_contract_structure(self, contract_text: str) -> dict:
        prompt = f"""
        Extrayez les informations clés suivantes du texte de contrat fourni et retournez-les sous forme de dictionnaire JSON. Assurez-vous que la sortie est un JSON valide et rien d'autre.
        - Parties impliquées (noms et rôles)
        - Date du contrat
        - Objet du contrat (description succincte)
        - Clauses principales (titres et un bref résumé de leur contenu)

        Texte du contrat :
        {contract_text}

        Retournez uniquement le dictionnaire JSON.
        """
        
        retries = 3
        for i in range(retries):
            try:
                model = genai.GenerativeModel('gemini-1.5-flash')
                response = model.generate_content(prompt)
                
                raw_content = response.text.strip()
                # Clean the raw content before attempting to parse JSON
                cleaned_content = self._extract_json_from_response(raw_content)
                
                json_data = json.loads(cleaned_content)
                return json_data
            except json.JSONDecodeError as e:
                print(f"Erreur de décodage JSON (tentative {i+1}/{retries}): {e}. Réponse brute: {raw_content}")
                if i < retries - 1:
                    time.sleep(2) # Wait before retrying
                else:
                    return {"error": f"Erreur de décodage JSON après {retries} tentatives: {e}", "raw_response": raw_content, "cleaned_response_attempt": cleaned_content}
            except Exception as e:
                print(f"Erreur inattendue (tentative {i+1}/{retries}): {e}")
                if i < retries - 1:
                    time.sleep(2)
                else:
                    return {"error": str(e)}
        return {"error": "Échec de l'analyse de la structure du contrat après plusieurs tentatives."}

if __name__ == '__main__':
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
    agent = ContractStructureAgent()
    structure = agent.analyze_contract_structure(sample_contract)
    print(structure)
