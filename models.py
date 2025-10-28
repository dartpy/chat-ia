import google.generativeai as genai

genai.configure(api_key="SUA-CHAVE-API")
modelos = genai.list_models()
for m in modelos:
    print(m)
