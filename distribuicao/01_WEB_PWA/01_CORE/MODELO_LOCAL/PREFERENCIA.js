// ==============================================================
// 🧠 PRIORIDADE DO SISTEMA — OLLAMA + FREEMALPI PRIMEIRO
// Regra: Tentar local PRIMEIRO → só usar API externa se necessário
// ==============================================================

const PREFERENCIA_MODELO = {
  DATA: "09/10/2026",
  FUNDADOR: "Elias Pereira de Sousa",
  REGRA_MESTRA: "Local primeiro. Externo só quando necessário.",

  // ============================================================
  // 🥇 1ª OPÇÃO — OLLAMA (no seu equipamento)
  // ============================================================
  OLLAMA: {
    PRIORIDADE: 1,
    NOME: "Ollama — Modelo Local",
    DESCRICAO: "Roda direto no seu computador. Sem internet. Sem custo. Sem chave externa.",
    COMO_FUNCIONA: [
      "Instala no Windows/Termux",
      "Baixa o modelo uma vez",
      "Responde instantaneamente",
      "Nada sai do seu equipamento",
      "Privacidade total — ninguém vê o que você pergunta"
    ],
    VANTAGENS: [
      "✅ Sem custo — nunca gasta 1 centavo",
      "✅ Sem internet — funciona off-line",
      "✅ Sem limite de tokens — ilimitado",
      "✅ Sem chave — sem cadastro — sem dependência",
      "✅ Roda em PC simples e em celular"
    ],
    COMANDO_INSTALACAO: "ollama serve",
    COMANDO_CHAMADA: "ollama run [modelo]",
    MODELOS_SUGERIDOS: [
      "llama3.2 — leve e rápido",
      "llama3.1 — potente e completo",
      "gemma — eficiente",
      "mistral — ágil"
    ],
    STATUS: "VERIFICAR — instalar se não estiver"
  },

  // ============================================================
  // 🥈 2ª OPÇÃO — FREEMALPI (Gratuito / Sem Chave)
  // ============================================================
  FREEMALPI: {
    PRIORIDADE: 2,
    NOME: "FreeMALPI — Gratuito e Aberto",
    DESCRICAO: "Acesso gratuito a modelos — sem chave, sem custo, sem limite conhecido",
    COMO_FUNCIONA: [
      "Conecta automaticamente quando on-line",
      "Sem necessidade de cadastro",
      "Sem armazenar dados pessoais",
      "Complementa o Ollama quando tarefa maior precisar"
    ],
    VANTAGENS: [
      "✅ Sem custo",
      "✅ Sem chave de API",
      "✅ Sem limite conhecido de uso",
      "✅ Complementa capacidade local",
      "✅ Funciona em qualquer ambiente"
    ],
    ENDERECO: "Integrado ao SOUSA 2.0 — acionado automaticamente",
    STATUS: "ATIVO — já disponível no sistema"
  },

  // ============================================================
  // 🥉 3ª OPÇÃO — APIS EXTERNAS (Cascata)
  // ============================================================
  CASCADA_EXTERNA: {
    PRIORIDADE: 3,
    NOME: "APIs Externas — OpenRouter e demais",
    DESCRICAO: "Usar SOMENTE quando local e gratuito não forem suficientes",
    REGRA: "Só acionar se Ollama e FreeMALPI não atenderem",
    LISTA: [
      "OpenRouter",
      "Demais APIs no Cofre"
    ]
  },

  // ============================================================
  // 🔄 FLUXO DE DECISÃO — O QUE O SISTEMA FAZ
  // ============================================================
  FLUXO: function() {
    return [
      "1️⃣ → Ollama está rodando? ✅ Usa ele — rápido, gratuito, local",
      "   ↳ Não está rodando ou precisa de mais? ⬇️",
      "2️⃣ → FreeMALPI disponível? ✅ Usa ele — gratuito, sem chave",
      "   ↳ Não disponível? ⬇️",
      "3️⃣ → Cascata de APIs ✅ Usa próxima — com aviso ao Fundador",
      "",
      "💡 Resumo: O mais próximo primeiro. O seu equipamento manda."
    ];
  },

  // ============================================================
  // 🛡️ PROTEÇÃO DE CUSTO
  // ============================================================
  ECONOMIA: {
    PRINCIPIO: "Evitar gasto sempre que possível",
    ALERTA_GASTO: "Se precisar usar API paga → avisar antes → pedir autorização",
    PREFERENCIA_PERMANENTE: "Ollama e FreeMALPI = padrão para sempre"
  }
};

// Execução
if (require.main === module) {
  console.log("\n");
  console.log("═".repeat(60));
  console.log("   🧠 PREFERÊNCIA DEFINITIVA — GRAVADA");
  console.log("═".repeat(60));
  console.log("");
  
  console.log("   🥇 1ª OPÇÃO — OLLAMA (Local)");
  console.log("      " + PREFERENCIA_MODELO.OLLAMA.DESCRICAO);
  PREFERENCIA_MODELO.OLLAMA.VANTAGENS.forEach(v => console.log("      " + v));
  console.log("");
  
  console.log("   🥈 2ª OPÇÃO — FREEMALPI (Gratuito)");
  console.log("      " + PREFERENCIA_MODELO.FREEMALPI.DESCRICAO);
  PREFERENCIA_MODELO.FREEMALPI.VANTAGENS.forEach(v => console.log("      " + v));
  console.log("");
  
  console.log("   🥉 3ª OPÇÃO — APIs Externas (Só se precisar)");
  console.log("      Usar SOMENTE quando local e gratuito não derem conta");
  console.log("");
  
  console.log("   🔄 FLUXO:");
  PREFERENCIA_MODELO.FLUXO().forEach(passo => console.log("   " + passo));
  console.log("");
  
  console.log("   ⚜️ REGRA DE OURO:");
  console.log("      O SEU EQUIPAMENTO PRIMEIRO.");
  console.log("      Sem gastar. Sem depender de fora.");
  console.log("      Só pedir de fora quando realmente necessário.");
  console.log("");
  console.log("═".repeat(60));
  console.log("   🟢 DEFINIDO — PARA SEMPRE");
  console.log("═".repeat(60));
  console.log("\n");
}

module.exports = PREFERENCIA_MODELO;
