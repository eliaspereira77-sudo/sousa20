// ==============================================================
// 🛡️ CASCATA DE APIS — RESERVA ESTRATÉGICA
// Fica guardada. Não gasta. Só aciona quando os primeiros não derem conta.
// ==============================================================

const CASCATA_RESERVA = {
  VERSAO: "2.0.0_RESERVA",
  DATA: "09/10/2026",
  PRINCIPIO: "Reserva não é despesa. É segurança. Só usa quando necessário.",

  // ============================================================
  // 🔄 ORDEM DE ACIONAMENTO — DEFINITIVA
  // ============================================================
  ORDEM: [
    {
      NIVEL: 1,
      NOME: "OLLAMA — LOCAL",
      STATUS: "PRIMEIRA LINHA",
      DESCRICAO: "No seu equipamento. Sem custo. Sem internet. Sem limite.",
      ACAO: "Usar sempre que disponível"
    },
    {
      NIVEL: 2,
      NOME: "FREEMALPI — GRATUITO",
      STATUS: "SEGUNDA LINHA",
      DESCRICAO: "Sem chave. Sem cadastro. Sem custo conhecido.",
      ACAO: "Usar quando Ollama estiver indisponível"
    },
    {
      NIVEL: 3,
      NOME: "CASCATA DE APIS — RESERVA",
      STATUS: "🔒 GUARDADA",
      DESCRICAO: "OpenRouter + demais APIs no Cofre — SEGURANÇA",
      ACAO: "ACIONAR SOMENTE QUANDO OS DOIS PRIMEIROS FALHAREM",
      ALERTA: "⚠️ USANDO RESERVA — Avisar Fundador que está entrando na Cascata"
    }
  ],

  // ============================================================
  // 📋 LISTA DA RESERVA
  // ============================================================
  RESERVA: {
    "OpenRouter": {
      FONTE: "Cofre de APIs",
      STATUS: "🔒 GUARDADA",
      LIMITE: "Conforme saldo/disponibilidade",
      AVISO: "Usando OpenRouter — reserva estratégica"
    },
    "API_02": {
      FONTE: "Cofre de APIs",
      STATUS: "🔒 GUARDADA",
      AVISO: "Usando API secundária"
    },
    "API_03": {
      FONTE: "Cofre de APIs",
      STATUS: "🔒 GUARDADA",
      AVISO: "Usando API terciária"
    }
    // Demais APIs do Cofre — todas na reserva
  },

  // ============================================================
  // 🧠 DECISÃO INTELIGENTE — QUEM ENTRA
  // ============================================================
  DECIDIR: function(disponivelOllama, disponivelFreeMALPI) {
    if (disponivelOllama) {
      return {
        USAR: "OLLAMA",
        TIPO: "LOCAL",
        MENSAGEM: "✅ Usando inteligência local — sem custo",
        ENTRAR_NA_RESERVA: false
      };
    }

    if (disponivelFreeMALPI) {
      return {
        USAR: "FREEMALPI",
        TIPO: "GRATUITO",
        MENSAGEM: "✅ Usando camada gratuita — sem custo",
        ENTRAR_NA_RESERVA: false
      };
    }

    // AQUI SÓ ENTRA QUANDO REALMENTE PRECISAR
    return {
      USAR: "CASCATA_DE_APIS",
      TIPO: "RESERVA",
      MENSAGEM: "⚠️ ACIONANDO RESERVA ESTRATÉGICA — Ollama e FreeMALPI indisponíveis",
      ENTRAR_NA_RESERVA: true,
      AVISO_FUNDADOR: "Estou usando a Cascata de APIs da reserva. Os motores locais estão indisponíveis."
    };
  },

  // ============================================================
  // 🛡️ PROTEÇÃO DE GASTO
  // ============================================================
  PROTECAO: {
    NUNCA_GASTAR_SEM_AVISO: true,
    PEDIR_AUTORIZACAO_SEM_CERTEZA: true,
    VOLTAR_AO_LOCAL_ASSIM_QUE_POSSIVEL: true,
    
    ALERTA_ENTRADA_RESERVA: function() {
      return "⚠️ ⚠️ ⚠️  ENTRANDO NA RESERVA ESTRATÉGICA  ⚠️ ⚠️ ⚠️\n" +
             "Os motores locais estão fora. Usando APIs da reserva.\n" +
             "Assim que Ollama ou FreeMALPI voltarem, voltamos imediatamente.\n" +
             "─────────────────────────────────────────────────────";
    },

    ALERTA_RETORNO_AO_LOCAL: function() {
      return "✅ ✅ ✅  VOLTANDO AO MOTOR LOCAL  ✅ ✅ ✅\n" +
             "Ollama/FreeMALPI disponível novamente. Reserva desativada.\n" +
             "Sem custo. Sem sair da sua máquina.\n" +
             "─────────────────────────────────────────────────────";
    }
  },

  // ============================================================
  // ✅ RELATÓRIO
  // ============================================================
  RELATORIO: function() {
    console.log("\n");
    console.log("═".repeat(60));
    console.log("   🛡️ CASCATA DE APIS — RESERVA ESTRATÉGICA");
    console.log("═".repeat(60));
    console.log("");
    
    this.ORDEM.forEach(nivel => {
      const icone = nivel.STATUS.includes("GUARDADA") ? "🔒" : "✅";
      console.log(`   ${icone} NÍVEL ${nivel.NIVEL} — ${nivel.NOME}`);
      console.log(`      ${nivel.DESCRICAO}`);
      console.log(`      → ${nivel.ACAO}`);
      console.log("");
    });
    
    console.log("   ⚜️ REGRA DE OURO:");
    console.log("      Local primeiro → Gratuito segundo → Reserva só quando necessário");
    console.log("      Ao entrar na reserva → avisar Fundador");
    console.log("      Ao voltar ao local → avisar Fundador");
    console.log("");
    console.log("═".repeat(60));
    console.log("   🟢 RESERVA GUARDADA · PRONTA · DISCIPLINADA");
    console.log("═".repeat(60));
    console.log("\n");
  }
};

// Execução
if (require.main === module) {
  CASCATA_RESERVA.RELATORIO();
}

module.exports = CASCATA_RESERVA;
