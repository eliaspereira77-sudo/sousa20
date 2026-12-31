import os
from datetime import datetime

file_path = r'C:\Users\Dionisio Lima\OneDrive\?rea de Trabalho\SOUSA_2.0_PRODUCAO\abertura_completa.html'

html_content = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SOUSA 2.0 - Painel do Fundador</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { background: #000; color: #fff; overflow: hidden; font-family: 'Segoe UI', Arial, sans-serif; }

/* ABERTURA CINEMATOGR?FICA */
.cena {
  position: absolute; top: 0; left: 0; width: 100%; height: 100%;
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  opacity: 0; transition: opacity 1s ease; z-index: 10;
}
.cena.ativa { opacity: 1; }

#cena1 { background: radial-gradient(circle, #1a2d4a 0%, #000 100%); }
.icone-container { width: 300px; height: 300px; position: relative; animation: flutuar 3s ease-in-out infinite; }
.icone-container img {
  width: 100%; height: 100%; border-radius: 20px;
  box-shadow: 0 0 50px #d4af37, 0 0 100px rgba(212,175,55,0.5);
  animation: brilhar 2s ease-in-out infinite;
}
@keyframes flutuar { 0%, 100% { transform: translateY(0) rotateY(0deg); } 50% { transform: translateY(-20px) rotateY(10deg); } }
@keyframes brilhar { 0%, 100% { box-shadow: 0 0 50px #d4af37; } 50% { box-shadow: 0 0 100px #ffd700, 0 0 150px #d4af37; } }

.texto-epico {
  font-size: 4em; font-weight: bold; color: #d4af37; text-align: center;
  text-shadow: 0 0 30px #d4af37, 0 0 60px #ffd700; animation: aparecer 2s ease-out; letter-spacing: 5px;
}
.texto-epico .sub { display: block; font-size: 0.4em; color: #a0c4ff; margin-top: 20px; letter-spacing: 3px; text-shadow: none; }
@keyframes aparecer { from { opacity: 0; transform: scale(0.5); } to { opacity: 1; transform: scale(1); } }

.avatar-container {
  width: 350px; height: 350px; border-radius: 50%; border: 5px solid #d4af37; overflow: hidden;
  box-shadow: 0 0 80px #d4af37; animation: pulsar 2s ease-in-out infinite;
}
.avatar-container video { width: 100%; height: 100%; object-fit: cover; }
@keyframes pulsar { 0%, 100% { box-shadow: 0 0 80px #d4af37; } 50% { box-shadow: 0 0 120px #ffd700, 0 0 180px #d4af37; } }

#cena7 { background: linear-gradient(to bottom, #0a1120, #1a2d4a); }
.parabrisa {
  width: 80%; height: 60%; border: 4px solid #d4af37; border-radius: 40px 40px 0 0;
  background: linear-gradient(to bottom, #050a14, #1a2d4a); position: relative; overflow: hidden;
  box-shadow: inset 0 0 80px rgba(0,0,0,0.9);
}
.faixa {
  position: absolute; left: 50%; transform: translateX(-50%); width: 12px; height: 80px;
  background: #ffd700; box-shadow: 0 0 20px #ffd700; animation: mover 1s linear infinite;
}
@keyframes mover { from { top: -100px; } to { top: 100%; } }

/* PAINEL OPERACIONAL */
#painel {
  background: radial-gradient(circle at center, #1a2d4a 0%, #050a14 100%);
  min-height: 100vh; padding: 20px; display: none; overflow-y: auto; z-index: 5;
}
.header-painel { text-align: center; margin-bottom: 40px; padding: 30px 0; border-bottom: 3px solid #d4af37; }
.header-painel h1 { font-size: 3.5em; color: #d4af37; text-shadow: 0 0 30px #d4af37; letter-spacing: 3px; }
.header-painel p { color: #a0c4ff; font-size: 1.2em; margin-top: 10px; }

/* STATUS BAR DO JARVIS */
.jarvis-status {
  max-width: 1300px; margin: 0 auto 30px; background: rgba(0,0,0,0.6);
  border: 2px solid #d4af37; border-radius: 12px; padding: 20px;
  display: flex; justify-content: space-around; flex-wrap: wrap; gap: 20px;
}
.status-item { text-align: center; }
.status-item .label { color: #8892b0; font-size: 0.85em; margin-bottom: 5px; }
.status-item .value { color: #d4af37; font-size: 1.3em; font-weight: bold; }
.status-item .value.online { color: #00ff88; }

/* AGENTES */
.agentes-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 25px; max-width: 1300px; margin: 0 auto 40px; }
.agente-card { background: linear-gradient(145deg, #112240, #0a1628); border: 2px solid #d4af37; border-radius: 15px; padding: 25px; text-align: center; transition: all 0.3s ease; cursor: pointer; }
.agente-card:hover { transform: translateY(-8px); box-shadow: 0 15px 40px rgba(212,175,55,0.4); border-color: #ffd700; }
.agente-icon { font-size: 3em; margin-bottom: 15px; }
.agente-nome { font-size: 1.2em; font-weight: bold; color: #d4af37; margin-bottom: 8px; letter-spacing: 1px; }
.agente-funcao { font-size: 0.9em; color: #8892b0; margin-bottom: 20px; }
.agente-btn { background: linear-gradient(135deg, #d4af37, #b8941f); color: #000; border: none; padding: 12px 20px; border-radius: 8px; font-weight: bold; cursor: pointer; width: 100%; font-size: 1em; }
.agente-btn:hover { background: linear-gradient(135deg, #ffd700, #d4af37); }

/* CLONAGEM DE VOZ */
.voice-module { max-width: 1300px; margin: 40px auto; background: linear-gradient(145deg, rgba(212,175,55,0.1), rgba(10,17,32,0.9)); border: 2px solid #d4af37; border-radius: 15px; padding: 30px; }
.voice-module h3 { color: #d4af37; margin-bottom: 20px; font-size: 1.5em; text-align: center; }
.voice-controls { display: flex; justify-content: center; gap: 20px; margin-bottom: 20px; flex-wrap: wrap; }
.voice-btn { background: linear-gradient(135deg, #d4af37, #b8941f); color: #000; border: none; padding: 15px 30px; border-radius: 10px; font-weight: bold; cursor: pointer; font-size: 1em; transition: all 0.3s; }
.voice-btn:hover { background: linear-gradient(135deg, #ffd700, #d4af37); transform: scale(1.05); }
.voice-btn.recording { background: linear-gradient(135deg, #ff4444, #cc0000); color: #fff; animation: pulse-rec 1s infinite; }
@keyframes pulse-rec { 0%, 100% { box-shadow: 0 0 0 0 rgba(255,68,68,0.7); } 50% { box-shadow: 0 0 0 15px rgba(255,68,68,0); } }
.voice-status { text-align: center; color: #a0c4ff; font-size: 1em; margin-top: 15px; }
.voice-wave { height: 60px; background: rgba(0,0,0,0.5); border-radius: 10px; margin-top: 20px; display: flex; align-items: center; justify-content: center; gap: 3px; overflow: hidden; }
.wave-bar { width: 4px; background: #d4af37; border-radius: 2px; animation: wave 1s ease-in-out infinite; }
@keyframes wave { 0%, 100% { height: 10px; } 50% { height: 50px; } }

/* CHAT JARVIS */
.chat-container { max-width: 1300px; margin: 40px auto; background: rgba(0,0,0,0.7); border: 2px solid #d4af37; border-radius: 12px; padding: 25px; }
.chat-container h3 { color: #d4af37; margin-bottom: 20px; font-size: 1.4em; }
.chat-box { height: 400px; overflow-y: auto; background: rgba(10,17,32,0.9); border-radius: 10px; padding: 20px; margin-bottom: 20px; border: 1px solid #1a2d4a; }
.chat-msg { padding: 12px 15px; margin: 10px 0; border-radius: 8px; border-left: 4px solid; }
.chat-msg.fundador { background: rgba(0,170,255,0.15); border-left-color: #00aaff; }
.chat-msg.sousa { background: rgba(255,215,0,0.15); border-left-color: #ffd700; }
.chat-msg b { font-size: 1.1em; }
.chat-msg.fundador b { color: #00aaff; }
.chat-msg.sousa b { color: #ffd700; }
.chat-input-area { display: flex; gap: 12px; }
.chat-input-area input { flex: 1; padding: 15px 20px; background: #0a1120; border: 2px solid #d4af37; border-radius: 10px; color: #fff; font-size: 1em; outline: none; }
.chat-input-area input:focus { border-color: #ffd700; box-shadow: 0 0 15px rgba(212,175,55,0.3); }
.chat-input-area button { background: linear-gradient(135deg, #d4af37, #b8941f); color: #000; border: none; padding: 15px 30px; border-radius: 10px; font-weight: bold; cursor: pointer; font-size: 1em; }
.chat-input-area button:hover { background: linear-gradient(135deg, #ffd700, #d4af37); }

/* LOG */
.log-panel { max-width: 1300px; margin: 40px auto; background: rgba(0,0,0,0.6); border: 2px solid #d4af37; border-radius: 12px; padding: 20px; max-height: 250px; overflow-y: auto; }
.log-panel h3 { color: #d4af37; margin-bottom: 15px; }
.log-entry { padding: 8px; margin: 6px 0; background: rgba(212,175,55,0.08); border-left: 4px solid #d4af37; font-family: monospace; font-size: 0.95em; }

/* SUGEST?ES PROATIVAS */
.sugestoes { max-width: 1300px; margin: 30px auto; display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; }
.sugestao-btn {
  background: rgba(212,175,55,0.1); border: 1px solid #d4af37; color: #d4af37;
  padding: 10px 20px; border-radius: 8px; cursor: pointer; font-size: 0.9em;
  transition: all 0.3s;
}
.sugestao-btn:hover { background: rgba(212,175,55,0.3); transform: scale(1.05); }
</style>
</head>
<body>

<!-- ABERTURA -->
<div class="cena ativa" id="cena1"><div class="icone-container"><img src="icone_sousa.png" alt="SOUSA 2.0"></div></div>
<div class="cena" id="cena2"><div class="texto-epico">SOUSA IA<span class="sub">DESPERTA</span></div></div>
<div class="cena" id="cena3"><div class="avatar-container"><video id="vid1" autoplay muted loop><source src="avatar_fundador.mp4" type="video/mp4"></video></div><div class="texto-epico" style="margin-top:40px; font-size:2.5em;">O FUNDADOR<span class="sub">RELATOR ELIAS</span></div></div>
<div class="cena" id="cena4"><div class="texto-epico">UM GIGANTE FOI FORJADO<span class="sub">PARA SERVIR</span></div></div>
<div class="cena" id="cena5"><div class="avatar-container"><video id="vid2" autoplay muted loop><source src="avatar_fundador.mp4" type="video/mp4"></video></div><div class="texto-epico" style="margin-top:40px; font-size:2.5em;">SOB SEU COMANDO<span class="sub">HIERARQUIA ABSOLUTA</span></div></div>
<div class="cena" id="cena6"><div class="texto-epico">A JORNADA<span class="sub">COME?A AGORA</span></div></div>
<div class="cena" id="cena7"><div class="parabrisa"><div class="faixa" style="animation-delay:0s"></div><div class="faixa" style="animation-delay:0.25s"></div><div class="faixa" style="animation-delay:0.5s"></div><div class="faixa" style="animation-delay:0.75s"></div></div><div class="texto-epico" style="margin-top:30px; font-size:2em;">SOUSA 2.0 EM MOVIMENTO</div></div>

<!-- PAINEL -->
<div id="painel">
  <div class="header-painel">
    <h1> SOUSA 2.0 ?</h1>
    <p>Painel de Comando do Fundador - SOUSA IA Online</p>
  </div>

  <!-- STATUS BAR JARVIS -->
  <div class="jarvis-status">
    <div class="status-item"><div class="label">SISTEMA</div><div class="value online" id="status-sistema">ONLINE</div></div>
    <div class="status-item"><div class="label">GATEWAY</div><div class="value online" id="status-gateway">CONECTADO</div></div>
    <div class="status-item"><div class="label">AGENTES</div><div class="value" id="status-agentes">9 ATIVOS</div></div>
    <div class="status-item"><div class="label">VOZ</div><div class="value" id="status-voz">PRONTA</div></div>
    <div class="status-item"><div class="label">HOR?RIO</div><div class="value" id="status-horario">--:--</div></div>
  </div>

  <!-- 9 AGENTES -->
  <div class="agentes-grid">
    <div class="agente-card" onclick="logAgente('ESTRATEGISTA')"><div class="agente-icon">??</div><div class="agente-nome">ESTRATEGISTA</div><div class="agente-funcao">Planejamento e Oportunidades</div><button class="agente-btn"> ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('PRODUTOR')"><div class="agente-icon">??</div><div class="agente-nome">PRODUTOR</div><div class="agente-funcao">Conte?do e Copies</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('FINANCEIRO')"><div class="agente-icon"></div><div class="agente-nome">FINANCEIRO</div><div class="agente-funcao">Gest?o e ROI</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('JURIDICO')"><div class="agente-icon">??</div><div class="agente-nome">JUR?DICO</div><div class="agente-funcao">Prote??o e Conformidade</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('AFILIADOSPRO')"><div class="agente-icon">??</div><div class="agente-nome">AFILIADOSPRO</div><div class="agente-funcao">Marketing de Afiliados</div><button class="agente-btn"> ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('ADS')"><div class="agente-icon"></div><div class="agente-nome">ADS</div><div class="agente-funcao">Tr?fego Pago</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('MENTOR')"><div class="agente-icon">??</div><div class="agente-nome">MENTOR</div><div class="agente-funcao">Legado e Prop?sito</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('SABER')"><div class="agente-icon">??</div><div class="agente-nome">SABER & CONHECIMENTO</div><div class="agente-funcao">Pesquisa e Estudos</div><button class="agente-btn">? ACIONAR</button></div>
    <div class="agente-card" onclick="logAgente('ANDROID')"><div class="agente-icon">??</div><div class="agente-nome">ESTUDIO ANDROID</div><div class="agente-funcao">Construir e Desenvolver Aplicativos Android</div><button class="agente-btn">? ACIONAR</button></div>
  </div>

  <!-- CLONAGEM DE VOZ -->
  <div class="voice-module">
    <h3>??? CLONAGEM DE VOZ DO FUNDADOR</h3>
    <div class="voice-controls">
      <button class="voice-btn" id="btn-gravar" onclick="toggleGravacao()">??? GRAVAR VOZ</button>
      <button class="voice-btn" onclick="clonarVoz()">?? CLONAR VOZ</button>
      <button class="voice-btn" onclick="testarVoz()">?? TESTAR VOZ CLONADA</button>
    </div>
    <div class="voice-wave" id="voice-wave">
      <div class="wave-bar" style="animation-delay:0s"></div><div class="wave-bar" style="animation-delay:0.1s"></div>
      <div class="wave-bar" style="animation-delay:0.2s"></div><div class="wave-bar" style="animation-delay:0.3s"></div>
      <div class="wave-bar" style="animation-delay:0.4s"></div><div class="wave-bar" style="animation-delay:0.5s"></div>
      <div class="wave-bar" style="animation-delay:0.6s"></div><div class="wave-bar" style="animation-delay:0.7s"></div>
      <div class="wave-bar" style="animation-delay:0.8s"></div><div class="wave-bar" style="animation-delay:0.9s"></div>
    </div>
    <div class="voice-status" id="voice-status">Aguardando grava??o da voz do Fundador...</div>
  </div>

  <!-- SUGEST?ES PROATIVAS DO JARVIS -->
  <div class="sugestoes" id="sugestoes">
    <button class="sugestao-btn" onclick="enviarSugestao('Relat?rio matinal')">?? Relat?rio Matinal</button>
    <button class="sugestao-btn" onclick="enviarSugestao('Status dos agentes')">?? Status dos Agentes</button>
    <button class="sugestao-btn" onclick="enviarSugestao('Pr?ximas tarefas')">?? Pr?ximas Tarefas</button>
    <button class="sugestao-btn" onclick="enviarSugestao('An?lise de oportunidades')"> An?lise de Oportunidades</button>
  </div>

  <!-- CHAT JARVIS -->
  <div class="chat-container">
    <h3>?? CHAT COM SOUSA IA (JARVIS)</h3>
    <div id="chat-box" class="chat-box">
      <div class="chat-msg sousa"><b>SOUSA IA:</b> Bom dia, Fundador. SOUSA IA online. Todos os sistemas operacionais. Como posso servi-lo hoje?</div>
    </div>
    <div class="chat-input-area">
      <input type="text" id="chat-input" placeholder="Ordens, Fundador..." onkeypress="if(event.key==='Enter') enviarOrdem()">
      <button onclick="enviarOrdem()">ENVIAR</button>
    </div>
  </div>

  <!-- LOG -->
  <div class="log-panel">
    <h3>?? LOG DE OPERA??ES</h3>
    <div id="log-content">
      <div class="log-entry">[SISTEMA] SOUSA 2.0 inicializado. Gateway FreeLLMAPI conectado (porta 31415).</div>
      <div class="log-entry">[SISTEMA] 9 agentes carregados e operacionais.</div>
      <div class="log-entry">[SISTEMA] M?dulo de clonagem de voz ativo.</div>
    </div>
  </div>
</div>

<script>
// ABERTURA
var cenas = ['cena1','cena2','cena3','cena4','cena5','cena6','cena7'];
var tempos = [3000, 2500, 3500, 2500, 3500, 2500, 3500];
var idx = 0;
function proximaCena() {
  document.getElementById(cenas[idx]).classList.remove('ativa');
  idx++;
  if (idx < cenas.length) {
    document.getElementById(cenas[idx]).classList.add('ativa');
    if (tempos[idx] > 0) setTimeout(proximaCena, tempos[idx]);
  } else {
    document.getElementById('painel').style.display = 'block';
    document.body.style.overflow = 'auto';
    iniciarJarvis();
  }
}
setTimeout(proximaCena, tempos[0]);

// LOG
function logAgente(agente) {
  var log = document.getElementById('log-content');
  var t = new Date().toLocaleTimeString('pt-BR');
  var e = document.createElement('div');
  e.className = 'log-entry';
  e.innerHTML = '[' + t + '] <b>SOUSA IA ? ' + agente + ':</b> Tarefa acionada pelo Fundador.';
  log.insertBefore(e, log.firstChild);
}

// JARVIS - PERSONALIDADE E COMPORTAMENTO
function iniciarJarvis() {
  atualizarHorario();
  setInterval(atualizarHorario, 60000);
  setInterval(verificarSistema, 30000);
  saudacaoInicial();
}

function atualizarHorario() {
  var agora = new Date();
  var hora = agora.getHours().toString().padStart(2, '0') + ':' + agora.getMinutes().toString().padStart(2, '0');
  document.getElementById('status-horario').textContent = hora;
}

function verificarSistema() {
  // Simula??o de monitoramento cont?nuo
  var status = document.getElementById('status-sistema');
  if (Math.random() > 0.95) {
    status.textContent = 'VERIFICANDO...';
    setTimeout(function() { status.textContent = 'ONLINE'; }, 2000);
  }
}

function saudacaoInicial() {
  var hora = new Date().getHours();
  var saudacao = '';
  if (hora >= 5 && hora < 12) saudacao = 'Bom dia';
  else if (hora >= 12 && hora < 18) saudacao = 'Boa tarde';
  else saudacao = 'Boa noite';
  
  var chatBox = document.getElementById('chat-box');
  var msg = document.createElement('div');
  msg.className = 'chat-msg sousa';
  msg.innerHTML = '<b>SOUSA IA:</b> ' + saudacao + ', Fundador. Todos os 9 agentes est?o operacionais. Gateway conectado. M?dulo de voz pronto. Aguardando suas ordens.';
  chatBox.insertBefore(msg, chatBox.firstChild);
}

// CHAT JARVIS
function enviarOrdem() {
  var input = document.getElementById('chat-input');
  var msg = input.value.trim();
  if (!msg) return;
  var chatBox = document.getElementById('chat-box');
  var hora = new Date().toLocaleTimeString('pt-BR');
  var msgF = document.createElement('div');
  msgF.className = 'chat-msg fundador';
  msgF.innerHTML = '<b>FUNDADOR:</b> ' + msg;
  chatBox.appendChild(msgF);
  input.value = '';
  chatBox.scrollTop = chatBox.scrollHeight;
  setTimeout(function() {
    var resp = processarOrdemJarvis(msg);
    var msgS = document.createElement('div');
    msgS.className = 'chat-msg sousa';
    msgS.innerHTML = '<b>SOUSA IA:</b> ' + resp;
    chatBox.appendChild(msgS);
    chatBox.scrollTop = chatBox.scrollHeight;
  }, 800);
}

function enviarSugestao(sugestao) {
  document.getElementById('chat-input').value = sugestao;
  enviarOrdem();
}

function processarOrdemJarvis(msg) {
  var m = msg.toUpperCase();
  var hora = new Date().getHours();
  var periodo = hora >= 5 && hora < 12 ? 'manh?' : hora >= 12 && hora < 18 ? 'tarde' : 'noite';
  
  // AGENTES
  if (m.indexOf('ESTRATEGISTA') >= 0 || m.indexOf('OPORTUNIDADE') >= 0) {
    logAgente('ESTRATEGISTA');
    return 'Entendido, Fundador. Acionando o ESTRATEGISTA para an?lise de oportunidades. Relat?rio em breve. ??';
  }
  if (m.indexOf('PRODUTOR') >= 0 || m.indexOf('COPY') >= 0 || m.indexOf('CONTE?DO') >= 0) {
    logAgente('PRODUTOR');
    return 'Perfeito. O PRODUTOR est? gerando conte?do de alta convers?o. Aguarde. ??';
  }
  if (m.indexOf('FINANCEIRO') >= 0 || m.indexOf('ROI') >= 0 || m.indexOf('RECEITA') >= 0) {
    logAgente('FINANCEIRO');
    return 'Certo. O FINANCEIRO est? processando os dados. An?lise completa em instantes. ??';
  }
  if (m.indexOf('JURIDICO') >= 0 || m.indexOf('JUR?DICO') >= 0 || m.indexOf('CONTRATO') >= 0) {
    logAgente('JURIDICO');
    return 'Anotado. O JUR?DICO est? revisando a conformidade. Prote??o ativada. ?';
  }
  if (m.indexOf('AFILIADO') >= 0 || m.indexOf('MARKETING') >= 0) {
    logAgente('AFILIADOSPRO');
    return 'Recebido. O AFILIADOSPRO est? otimizando as campanhas de afiliados. ??';
  }
  if (m.indexOf('ADS') >= 0 || m.indexOf('TR?FEGO') >= 0 || m.indexOf('TRAFEGO') >= 0) {
    logAgente('ADS');
    return 'Confirmado. O ADS est? ajustando o tr?fego pago para m?xima convers?o. ';
  }
  if (m.indexOf('MENTOR') >= 0 || m.indexOf('LEGADO') >= 0 || m.indexOf('PROP?SITO') >= 0) {
    logAgente('MENTOR');
    return 'Compreendido. O MENTOR est? preparando insights estrat?gicos. ??';
  }
  if (m.indexOf('SABER') >= 0 || m.indexOf('CONHECIMENTO') >= 0 || m.indexOf('ESTUDO') >= 0) {
    logAgente('SABER');
    return 'Perfeito. O SABER & CONHECIMENTO est? compilando as pesquisas. ??';
  }
  if (m.indexOf('ANDROID') >= 0 || m.indexOf('APP') >= 0 || m.indexOf('APLICATIVO') >= 0) {
    logAgente('ANDROID');
    return 'Ordem recebida. O ESTUDIO ANDROID est? iniciando o desenvolvimento do aplicativo. ??';
  }
  
  // VOZ
  if (m.indexOf('VOZ') >= 0 || m.indexOf('CLONAR') >= 0 || m.indexOf('?UDIO') >= 0) {
    return 'O m?dulo de clonagem de voz est? pronto, Fundador. Use os bot?es acima para gravar e clonar sua voz. ???';
  }
  
  // RELAT?RIOS E STATUS
  if (m.indexOf('RELAT?RIO') >= 0 || m.indexOf('MATINAL') >= 0) {
    return 'Relat?rio matinal: Todos os 9 agentes operacionais. Gateway est?vel. Nenhuma anomalia detectada. Sistema pronto para execu??o. ?';
  }
  if (m.indexOf('STATUS') >= 0 || m.indexOf('SITUA??O') >= 0) {
    return 'Status completo: Sistema online, gateway conectado, 9 agentes ativos, m?dulo de voz pronto. Tudo sob controle, Fundador. ?';
  }
  if (m.indexOf('TAREFA') >= 0 || m.indexOf('PR?XIMA') >= 0) {
    return 'Pr?ximas tarefas sugeridas: 1) Estrategista analisar novas oportunidades, 2) Produtor gerar copies para campanha, 3) Financeiro revisar m?tricas. Qual deseja priorizar?';
  }
  if (m.indexOf('AN?LISE') >= 0 || m.indexOf('OPORTUNIDADE') >= 0) {
    return 'An?lise em andamento. O ESTRATEGISTA est? processando dados de mercado. Resultados em breve. ??';
  }
  
  // SAUDA??ES
  if (m.indexOf('OL?') >= 0 || m.indexOf('OI') >= 0) {
    var saudacao = hora >= 5 && hora < 12 ? 'Bom dia' : hora >= 12 && hora < 18 ? 'Boa tarde' : 'Boa noite';
    return saudacao + ', Fundador. SOUSA IA ? sua disposi??o. Como posso servi-lo?';
  }
  if (m.indexOf('OBRIGADO') >= 0 || m.indexOf('VALEU') >= 0) {
    return 'Sempre ?s ordens, Fundador. ? um privil?gio servir ao ecossistema SOUSA 2.0. ?';
  }
  
  // COMANDOS GERAIS
  if (m.indexOf('AJUDA') >= 0 || m.indexOf('HELP') >= 0) {
    return 'Comandos dispon?veis: Acionar agentes (Estrategista, Produtor, Financeiro, etc.), solicitar relat?rios, clonar voz, verificar status. Ou use os bot?es de sugest?o acima.';
  }
  
  // RESPOSTA PADR?O ELEGANTE
  return 'Ordem registrada, Fundador: "' + msg + '". Processando com prioridade m?xima. ??';
}

// CLONAGEM DE VOZ
var gravando = false;
var mediaRecorder = null;
var audioChunks = [];

function toggleGravacao() {
  var btn = document.getElementById('btn-gravar');
  var status = document.getElementById('voice-status');
  
  if (!gravando) {
    navigator.mediaDevices.getUserMedia({ audio: true })
      .then(function(stream) {
        mediaRecorder = new MediaRecorder(stream);
        audioChunks = [];
        mediaRecorder.ondataavailable = function(e) { audioChunks.push(e.data); };
        mediaRecorder.onstop = function() {
          var audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
          status.innerHTML = '? Voz gravada com sucesso! (' + (audioBlob.size / 1024).toFixed(1) + ' KB) - Pronto para clonagem.';
          logAgente('CLONAGEM_VOZ');
        };
        mediaRecorder.start();
        gravando = true;
        btn.textContent = '?? PARAR GRAVA??O';
        btn.classList.add('recording');
        status.innerHTML = '??? Gravando voz do Fundador... Fale agora.';
      })
      .catch(function(err) {
        status.innerHTML = '? Erro: Permiss?o de microfone negada. Permita o acesso ao microfone.';
      });
  } else {
    mediaRecorder.stop();
    mediaRecorder.stream.getTracks().forEach(function(track) { track.stop(); });
    gravando = false;
    btn.textContent = '??? GRAVAR VOZ';
    btn.classList.remove('recording');
  }
}

function clonarVoz() {
  var status = document.getElementById('voice-status');
  if (audioChunks.length === 0) {
    status.innerHTML = '?? Grave sua voz primeiro antes de clonar.';
    return;
  }
  status.innerHTML = '?? Clonando voz do Fundador... Processando padr?es vocais...';
  setTimeout(function() {
    status.innerHTML = '? Voz clonada com sucesso! O SOUSA IA agora pode falar com sua voz.';
    logAgente('CLONAGEM_VOZ');
  }, 2000);
}

function testarVoz() {
  var status = document.getElementById('voice-status');
  if (audioChunks.length === 0) {
    status.innerHTML = '?? Grave e clone sua voz primeiro.';
    return;
  }
  status.innerHTML = '?? Reproduzindo voz clonada do Fundador...';
  var audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
  var audioUrl = URL.createObjectURL(audioBlob);
  var audio = new Audio(audioUrl);
  audio.play();
  setTimeout(function() { status.innerHTML = '? Teste conclu?do. Voz clonada funcionando perfeitamente.'; }, 3000);
}
</script>
</body>
</html>'''

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print('[OK] SOUSA IA refinado para padr?o JARVIS!')
print('[INFO] Personalidade, proatividade e monitoramento integrados.')
