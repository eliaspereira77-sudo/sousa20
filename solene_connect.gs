/**
 * SOUSA 2.0 — INTEGRAÇÃO SOLENE (BASE44 SUPERAGENT API)
 * Requer a Script Property: BASE44_TOKEN
 */
function falarComSolene(mensagem) {
  var token = PropertiesService.getScriptProperties().getProperty("BASE44_TOKEN");
  if (!token) throw new Error("BASE44_TOKEN nao configurado nas ScriptProperties.");

  var base = "https://app.base44.com/api/agents/6a543dff3f190ee2032b446b";
  var headers = { "Authorization": "Bearer " + token };

  // 1) Buscar/criar a conversa padrao
  var convResp = UrlFetchApp.fetch(base + "/conversations", {
    method: "get",
    headers: headers,
    muteHttpExceptions: true
  });
  if (convResp.getResponseCode() !== 200) {
    throw new Error("Base44 erro " + convResp.getResponseCode() + " ao buscar conversa: " + convResp.getContentText().substring(0, 200));
  }
  var conversa = JSON.parse(convResp.getContentText());
  var conversationId = Array.isArray(conversa) ? conversa[0].id : conversa.id;
  if (!conversationId) throw new Error("Nenhuma conversa retornada pelo Base44.");

  // 2) Enviar a mensagem
  var msgResp = UrlFetchApp.fetch(base + "/conversations/" + conversationId + "/messages", {
    method: "post",
    contentType: "application/json",
    headers: headers,
    payload: JSON.stringify({ content: mensagem }),
    muteHttpExceptions: true
  });
  if (msgResp.getResponseCode() !== 200) {
    throw new Error("Base44 erro " + msgResp.getResponseCode() + " ao enviar mensagem: " + msgResp.getContentText().substring(0, 200));
  }
  return JSON.parse(msgResp.getContentText());
}
