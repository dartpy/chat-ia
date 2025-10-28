import os
import google.generativeai as genai
from PyPDF2 import PdfReader
from dotenv import load_dotenv

# pip install google-generativeai PyPDF2 python-dotenv

# Configurar a Chave da API e Modelo do Gemini

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("API_KEY não encontrada no .env!")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-2.5-pro") 


# Extração do PDF

def extrair_texto_pdf(caminho_pdf):
    leitor = PdfReader(caminho_pdf)
    texto = ""
    for pagina in leitor.pages:
        texto_extraido = pagina.extract_text()
        if texto_extraido:
            texto += texto_extraido
    return texto

pdf_path = "CAMINHO-DO-PDF"

print("Lendo PDF...")
texto_pdf = extrair_texto_pdf(pdf_path)
print("PDF carregado!")

# Interação com a IA

print("Digite sua pergunta (ou 'sair' para encerrar):\n")

while True:
    pergunta = input("Pergunta: ")
    if pergunta.lower() == "sair":
        break

    prompt = f"""
    Com base no texto abaixo (extraído do PDF), responda claramente à pergunta:

    Texto:
    {texto_pdf}  
    Pergunta:
    {pergunta}
    """

    try:
        resposta = model.generate_content(prompt)
        print("\nResposta:", resposta.text, "\n")
    except Exception as e:
        print("Erro ao gerar resposta:", e)
