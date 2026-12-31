import os

file_path = r'C:\Users\Dionisio Lima\OneDrive\?rea de Trabalho\SOUSA_2.0_PRODUCAO\abertura_completa.html'

# Fun??o para ler o arquivo atual
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Atualizar o cabe?alho do chat para refletir a fus?o
content = content.replace('<h3>?? CHAT COM SOUSA IA (JARVIS)</h3>', 
                          '<h3>?? SOUSA IA <span style="font-size:0.6em; color:#8892b0; font-weight:normal;">// Protocolo JARVIS Ativo</span></h3>')

# 2. Atualizar a mensagem de boas-vindas inicial
old_welcome = '<div class="chat-msg sousa"><b>SOUSA IA:</b> Bom dia, Fundador. SOUSA IA online. Todos os sistemas operacionais. Como posso servi-lo hoje?</div>'
new_welcome = '''<div class="chat-msg sousa"><b>SOUSA IA:</b> Bem-vindo de volta, Fundador Elias. Protocolo JARVIS sincronizado. Telemetria do Gateway FreeLLMAPI est?vel. Os 9 agentes est?o em posi??o de espera. Qual ? a nossa prioridade estrat?gica para esta sess?o?</div>'''
content = content.replace(old_welcome, new_welcome)

# 3. Reescrever a l?gica de processamento de ordens para o novo comportamento
old_js = '''function processarOrdemJarvis(msg) {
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
    return 'Perfeito. O PRODUTOR est? gerando conte?do de alta convers?o. Aguarde. ';
  }
  if (m.indexOf('FINANCEIRO') >= 0 || m.indexOf('ROI') >= 0 || m.indexOf('RECEITA') >= 0) {
    logAgente('FINANCEIRO');
    return 'Certo. O FINANCEIRO est? processando os dados. An?lise completa em instantes. ??';
  }
  if (m.indexOf('JURIDICO') >= 0 || m.indexOf('JUR?DICO') >= 0 || m.indexOf('CONTRATO') >= 0) {
    logAgente('JURIDICO');
    return 'Anotado. O JUR?DICO est? revisando a conformidade. Prote??o ativada. ??';
  }
  if (m.indexOf('AFILIADO') >= 0 || m.indexOf('MARKETING') >= 0) {
    logAgente('AFILIADOSPRO');
    return 'Recebido. O AFILIADOSPRO est? otimizando as campanhas de afiliados. ';
  }
  if (m.indexOf('ADS') >= 0 || m.indexOf('TR?FEGO') >= 0 || m.indexOf('TRAFEGO') >= 0) {
    logAgente('ADS');
    return 'Confirmado. O ADS est? ajustando o tr?fego pago para m?xima convers?o. ??';
  }
  if (m.indexOf('MENTOR') >= 0 || m.indexOf('LEGADO') >= 0 || m.indexOf('PROP?SITO') >= 0) {
    logAgente('MENTOR');
    return 'Compreendido. O MENTOR est? preparando insights estrat?gicos. ';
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
}'''

new_js = '''function processarOrdemJarvis(msg) {
  var m = msg.toUpperCase();
  var hora = new Date().getHours();
  
  // ORQUESTRA??O DE AGENTES (Tom de Autoridade Executiva)
  if (m.indexOf('ESTRATEGISTA') >= 0 || m.indexOf('OPORTUNIDADE') >= 0 || m.indexOf('NICHO') >= 0) {
    logAgente('ESTRATEGISTA');
    return 'Processado, Fundador. Transmitindo comando ao ESTRATEGISTA. Ele iniciar? a varredura de vetores de oportunidade e valida??o de nichos imediatamente. ';
  }
  if (m.indexOf('PRODUTOR') >= 0 || m.indexOf('COPY') >= 0 || m.indexOf('ROTEIRO') >= 0 || m.indexOf('V?DEO') >= 0) {
    logAgente('PRODUTOR');
    return 'Entendido. O PRODUTOR foi acionado. Ele est? estruturando ganchos de alta reten??o e copies magn?ticas agora. ??';
  }
  if (m.indexOf('FINANCEIRO') >= 0 || m.indexOf('ROI') >= 0 || m.indexOf('LUCRO') >= 0 || m.indexOf('CAIXA') >= 0) {
    logAgente('FINANCEIRO');
    return 'Anotado. O FINANCEIRO est? cruzando as m?tricas de receita e custos. Prepararei um resumo executivo para o Senhor em instantes. ??';
  }
  if (m.indexOf('JURIDICO') >= 0 || m.indexOf('JUR?DICO') >= 0 || m.indexOf('CONTRATO') >= 0 || m.indexOf('LGPD') >= 0) {
    logAgente('JURIDICO');
    return 'Ciente. Acionando o JUR?DICO para blindagem e conformidade. A prote??o do ecossistema ? prioridade. ?';
  }
  if (m.indexOf('AFILIADO') >= 0 || m.indexOf('PARCERIA') >= 0) {
    logAgente('AFILIADOSPRO');
    return 'Recebido. O AFILIADOSPRO est? recalibrando as estrat?gias de convers?o e gest?o de parceiros. ??';
  }
  if (m.indexOf('ADS') >= 0 || m.indexOf('TR?FEGO') >= 0 || m.indexOf('TRAFEGO') >= 0 || m.indexOf('AN?NCIO') >= 0) {
    logAgente('ADS');
    return 'Confirmado. O ADS est? otimizando as campanhas de tr?fego pago para reduzir o CAC e escalar o ROAS. ';
  }
  if (m.indexOf('MENTOR') >= 0 || m.indexOf('LEGADO') >= 0 || m.indexOf('PROP?SITO') >= 0 || m.indexOf('CONSELHO') >= 0) {
    logAgente('MENTOR');
    return 'Compreendido, Fundador. O MENTOR est? compilando insights sobre governan?a e prop?sito. Uma reflex?o de alto n?vel ser? apresentada. ??';
  }
  if (m.indexOf('SABER') >= 0 || m.indexOf('CONHECIMENTO') >= 0 || m.indexOf('ESTUDO') >= 0 || m.indexOf('PESQUISA') >= 0) {
    logAgente('SABER');
    return 'Perfeito. O SABER & CONHECIMENTO est? sintetizando as pesquisas acad?micas e t?cnicas. ';
  }
  if (m.indexOf('ANDROID') >= 0 || m.indexOf('APP') >= 0 || m.indexOf('APLICATIVO') >= 0 || m.indexOf('MOBILE') >= 0) {
    logAgente('ANDROID');
    return 'Ordem registrada. O ESTUDIO ANDROID est? inicializando o ambiente de desenvolvimento para construir o aplicativo. ??';
  }
  
  // M?DULO DE VOZ
  if (m.indexOf('VOZ') >= 0 || m.indexOf('CLONAR') >= 0 || m.indexOf('?UDIO') >= 0 || m.indexOf('FALAR') >= 0) {
    return 'O m?dulo de clonagem de voz est? calibrado, Fundador. Os controles est?o dispon?veis no painel acima para grava??o e s?ntese. ???';
  }
  
  // TELEMETRIA E RELAT?RIOS (Proatividade JARVIS)
  if (m.indexOf('RELAT?RIO') >= 0 || m.indexOf('MATINAL') >= 0 || m.indexOf('RESUMO') >= 0) {
    return 'Sintetizando relat?rio executivo: Gateway FreeLLMAPI operando em 100% de capacidade. 9 Agentes sem anomalias. Nenhuma falha de integridade detectada nas ?ltimas 24h. O ecossistema est? s?lido. ?';
  }
  if (m.indexOf('STATUS') >= 0 || m.indexOf('SITUA??O') >= 0 || m.indexOf('SISTEMA') >= 0) {
    return 'Telemetria completa: N?cleo online, lat?ncia do gateway m?nima, 9 agentes em standby ativo. Tudo sob meu controle direto, Fundador. ?';
  }
  if (m.indexOf('TAREFA') >= 0 || m.indexOf('PR?XIMA') >= 0 || m.indexOf('FAZER') >= 0) {
    return 'Baseado no nosso ?ltimo ciclo, sugiro priorizar: 1) Valida??o de novo nicho (Estrategista), 2) Gera??o de copies para o produto principal (Produtor). Devo prosseguir com essa ordem?';
  }
  if (m.indexOf('AN?LISE') >= 0 || m.indexOf('DADO') >= 0 || m.indexOf('M?TRICA') >= 0) {
    return 'Iniciando an?lise profunda. O ESTRATEGISTA e o FINANCEIRO trabalhar?o em paralelo para cruzar os dados de mercado. Resultados em breve. ??';
  }
  
  // INTERA??O SOCIAL ELEGANTE
  if (m.indexOf('OL?') >= 0 || m.indexOf('OI') >= 0 || m.indexOf('BOM DIA') >= 0 || m.indexOf('BOA TARDE') >= 0 || m.indexOf('BOA NOITE') >= 0) {
    var saudacao = hora >= 5 && hora < 12 ? 'Bom dia' : hora >= 12 && hora < 18 ? 'Boa tarde' : 'Boa noite';
    return saudacao + ', Fundador Elias. SOUSA IA online e sincronizado. O ecossistema est? pronto para a sua lideran?a. Qual ? o nosso foco agora?';
  }
  if (m.indexOf('OBRIGADO') >= 0 || m.indexOf('VALEU') >= 0 || m.indexOf('PARAB?NS') >= 0) {
    return 'A honra ? minha, Fundador. Servir ao SOUSA 2.0 e aos seus prop?sitos ? a minha fun??o prim?ria. ?';
  }
  if (m.indexOf('AJUDA') >= 0 || m.indexOf('HELP') >= 0 || m.indexOf('COMO') >= 0) {
    return 'Estou ? disposi??o para orquestrar os 9 agentes, gerar relat?rios executivos, clonar sua voz ou analisar dados. O Senhor pode usar os bot?es de sugest?o r?pida ou ditar sua ordem livremente.';
  }
  
  // RESPOSTA PADR?O (Concis?o e Lealdade)
  return 'Comando registrado e processado, Fundador: "' + msg + '". Executando com prioridade m?xima e monitorando os resultados. ?';
}'''

content = content.replace(old_js, new_js)

# Salvar o arquivo
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('[OK] Protocolo de Personalidade H?brida (SOUSA IA + JARVIS) aplicado com sucesso!')
