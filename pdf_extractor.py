from pypdf import PdfReader
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Erreur lors de l'extraction du texte du PDF : {e}")
        return ""
    return text

if __name__ == '__main__':
    # Exemple d'utilisation
    sample_pdf_path = os.getcwd()+"/upload/ServicesAgreementSample.pdf"
    extracted_text = extract_text_from_pdf(sample_pdf_path)
    print(extracted_text[:500]) # Afficher les 500 premiers caractères pour vérification


