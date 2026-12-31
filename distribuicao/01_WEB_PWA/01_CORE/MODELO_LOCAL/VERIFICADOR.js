// ==============================================================
// 🔧 VERIFICADOR — OLLAMA + FREEMALPI
// ==============================================================

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const VERIFICADOR = {
  OLLAMA_INSTALADO: false,
  OLLAMA_RODANDO: false,
  FREEMALPI_ATIVO: false,

  VERIFICAR_OLLAMA: function() {
    try {
      execSync('ollama --version', { stdio: 'ignore' });
      this.OLLAMA_INSTALADO = true;
      
      try {
        execSync('ollama ps', { stdio: 'ignore' });
        this.OLLAMA_RODANDO = true;
      } catch {
        this.OLLAMA_RODANDO = false;
      }
    } catch {
      this.OLLAMA_INSTALADO = false;
    }
  },

  VERIFICAR_FREEMALPI: function() {
    // Verificar no Cofre de APIs
    try {
      const caminho = path.join(__dirname, '..', 'COFRE_APIS', 'COFRE_LEITURA_AUTO.js');
      if (fs.existsSync(caminho)) {
        this.FREEMALPI_ATIVO = true;
      }
    } catch {
      this.FREEMALPI_ATIVO = false;
    }
  },

  RELATORIO: function() {
    this.VERIFICAR_OLLAMA();
    this.VERIFICAR_FREEMALPI();
    
    console.log("\n");
    console.log("═══════════════════════════════════════");
    console.log("   🧠 STATUS — MOTOR DE INTELIGÊNCIA");
    console.log("═══════════════════════════════════════");
    console.log("");
    
    if (this.OLLAMA_INSTALADO) {
      console.log("   🟢 OLLAMA — Instalado");
      console.log("      Status: " + (this.OLLAMA_RODANDO ? "✅ Rodando" : "⚠️ Parado — digite: ollama serve"));
    } else {
      console.log("   ⚠️ OLLAMA — Não instalado ainda");
      console.log("      Instalar: ollama.com/download");
    }
    console.log("");
    
    if (this.FREEMALPI_ATIVO) {
      console.log("   🟢 FREEMALPI — Ativo e integrado");
    } else {
      console.log("   ⚠️ FREEMALPI — Aguardando integração");
    }
    console.log("");
    
    if (this.OLLAMA_INSTALADO && this.OLLAMA_RODANDO) {
      console.log("   🎯 PRONTO — Usando inteligência LOCAL");
      console.log("      Sem custo · Sem sair da sua máquina · Sem limite");
    } else if (this.FREEMALPI_ATIVO) {
      console.log("   🎯 ATIVO — Usando FREEMALPI");
      console.log("      Gratuito · Sem chave · Sem custo");
    } else {
      console.log("   ⚠️ Aguardando instalação do Ollama para funcionar 100% local");
    }
    console.log("");
  }
};

if (require.main === module) {
  VERIFICADOR.RELATORIO();
}

module.exports = VERIFICADOR;
