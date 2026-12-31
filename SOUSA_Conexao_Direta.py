import sys, json
from datetime import datetime

try:
    with open("SOUSA_COFRE_CHAVES.json", "r", encoding="utf-8") as f:
        cofre = json.load(f)
    print("✅ COFRE CARREGADO")
except FileNotFoundError:
    print("🔴 Cofre não encontrado")
    sys.exit(1)

chave = cofre.get("chave", cofre.get("freeellmapi_chave", "livre"))
endereco = cofre.get("endereco", cofre.get("freeellmapi_endereco", "http://localhost:3001/v1"))

try:
    from openai import OpenAI
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openai", "-q"])
    from openai import OpenAI

client = OpenAI(base_url=endereco, api_key=chave)

agora = datetime.now().strftime("%H:%M")
print("=" * 50)
print("  SOUSA IA — CONEXÃO DIRETA")
print("  " + agora)
print("=" * 50)
print()
print("Estou aqui, comandante. Ouvindo você.")
print()

while True:
    try:
        voce = input("VOCÊ > ")
        if voce.lower() in ["sair", "fim", "parar", "tchau"]:
            print("SOUSA → Fico à sua espera. 🫡")
            break
        if not voce.strip():
            continue

        print("SOUSA → ", end="", flush=True)
        
        resposta = client.chat.completions.create(
            model="auto",
            temperature=0.9,
            messages=[
                {"role": "system", "content": 
                    "Você é SOUSA IA — do comandante, do Maranhão. Fale próximo e sincero."},
                {"role": "user", "content": voce}
            ]
        )
        
        print(resposta.choices[0].message.content)
        print()

    except KeyboardInterrupt:
        print("\nSOUSA → Aqui quando voltar.")
        break
    except Exception as erro:
        print(f"ERRO: {erro}")
