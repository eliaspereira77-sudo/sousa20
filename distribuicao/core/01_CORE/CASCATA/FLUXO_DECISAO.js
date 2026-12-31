// ==============================================================
// 🔗 PONTE — CONECTAR PREFERÊNCIA + CASCATA
// ==============================================================

const PREFERENCIA = require('../MODELO_LOCAL/PREFERENCIA.js');
const CASCATA = require('./CASCATA_RESERVA.js');

// Simulação de verificação para demonstração
const fluxo = CASCATA.DECIDIR(false, false); // ← false = teste de acionamento da reserva

console.log("📋 SIMULAÇÃO DE FLUXO:");
console.log("");
console.log("   Se Ollama estiver ✅ → usa ele");
console.log("   Se FreeMALPI estiver ✅ → usa ele");
console.log("   Se os dois estiverem ❌ →");
console.log("");
console.log("   " + fluxo.MENSAGEM);
console.log("");
console.log("   " + CASCATA.PROTECAO.ALERTA_ENTRADA_RESERVA());
console.log("");
console.log("   Quando voltarem →");
console.log("   " + CASCATA.PROTECAO.ALERTA_RETORNO_AO_LOCAL());
console.log("");
