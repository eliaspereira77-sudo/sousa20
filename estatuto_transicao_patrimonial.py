import json, os

def registrar_estatuto():
    print("[SOUSA IA] Registrando o Estatuto de Transição Patrimonial do Fundador...")
    
    estatuto = {
        "fundador": "Elias Pereira de Sousa",
        "idade_marco": 50,
        "missao_suprema": "Transição do trabalho braçal e dependência de renda linear para a soberania patrimonial baseada em ativos digitais e inteligência.",
        "pilar_economico": "Construção de fontes de receita de médio e longo prazo para independência financeira total, quitação de débitos e aposentadoria soberana.",
        "filosofia": "Trabalhar com a mente, automatizar a execução e construir valor real sem depender de promessas governamentais.",
        "status": "Ativo e Gravado no Núcleo do Ecossistema"
    }
    
    os.makedirs("CONFIG", exist_ok=True)
    with open("CONFIG/estatuto_transicao_patrimonial.json", "w", encoding="utf-8") as f:
        json.dump(estatuto, f, indent=4, ensure_ascii=False)
        
    print("\n[SUCESSO] Estatuto de Transição Patrimonial gravado com sucesso.")
    print("[SOUSA IA] Todos os fluxos da holding operam agora sob esta diretriz de liberdade financeira.")

if __name__ == "__main__":
    registrar_estatuto()
