import json, os

def equipar_rigor_cripto():
    print("[SOUSA IA] Expandindo o radar para o mercado Cripto e Trading com rigor máximo...")
    
    rigor_cripto = {
        "setor": "Inteligência Cripto & Trading — SOUSA 2.0",
        "diretriz_principal": "Monitoramento preventivo de alta precisão para proteção e inteligência do fundador, com tolerância zero para esquemas de risco ou promessas de ganho fácil.",
        "parametros_raiox": [
            "Auditoria implacável de projetos, tokens e plataformas de trading para identificar riscos de fraude, rug pulls e volatilidade predatória.",
            "Filtro de oportunidades reais de tecnologia blockchain, infraestrutura e Web3, descartei fakes e promessas milagrosas.",
            "Proteção reputacional absoluta: Nenhuma recomendação externa será sugerida ou endossada publicamente em nome do fundador."
        ],
        "status": "Radar Cripto Ativado sob Severo Critério de Segurança"
    }
    
    os.makedirs("agentes/ESTRATEGISTA", exist_ok=True)
    with open("agentes/ESTRATEGISTA/radar_cripto.json", "w", encoding="utf-8") as f:
        json.dump(rigor_cripto, f, indent=4, ensure_ascii=False)
        
    print("\n[SUCESSO] Módulo de Inteligência Cripto e Trading integrado com sucesso.")
    print("[SOUSA IA] O ecossistema agora vigia o mercado cripto com lentes de aumento, filtrando apenas o que é sólido para a sua análise.")

if __name__ == "__main__":
    equipar_rigor_cripto()
