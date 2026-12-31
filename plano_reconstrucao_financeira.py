import json, os

def configurar_plano_financeiro():
    print("[SOUSA IA] Configurando o Plano de Reconstrução Patrimonial e Quitação Soberana...")
    
    plano_financeiro = {
        "objetivo_supremo": "Geração de receita consistente a médio e longo prazo para reestruturação financeira e quitação de débitos do fundador.",
        "principios_operacionais": [
            "Foco absoluto em ativos de alta margem e baixo custo fixo: Infoprodutos (Amazon KDP), e-commerce automatizado e tráfego orgânico/pago de alta conversão.",
            "Reinvestimento inteligente do caixa gerado para expansão dos canais de receita passiva e ativa da holding.",
            "Tolerância zero para atalhos duvidosos ou esquemas de enriquecimento rápido; o crescimento será sustentável, ético e definitivo."
        ],
        "status": "Plano de Reconstrução Ativado no Núcleo Estratégico"
    }
    
    os.makedirs("CONFIG", exist_ok=True)
    with open("CONFIG/plano_reconstrucao_financeira.json", "w", encoding="utf-8") as f:
        json.dump(plano_financeiro, f, indent=4, ensure_ascii=False)
        
    print("\n[SUCESSO] Plano de Reconstrução Financeira gravado em CONFIG/plano_reconstrucao_financeira.json.")
    print("[SOUSA IA] Todos os agentes de receita estão sintonizados na missão de fortalecer o caixa da holding e limpar o nome do fundador com honra.")

if __name__ == "__main__":
    configurar_plano_financeiro()
