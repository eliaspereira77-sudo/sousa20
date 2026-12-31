function doPost(e) {
  try {
    const data = JSON.parse((e.postData && e.postData.contents) || "{}");
    const cache = CacheService.getScriptCache();
    const action = data.action || "";
    const agora = Date.now();

    if (action === "presence_ping") {
      const user = String(data.user || "Visitante").trim().slice(0, 40);
      const raw = cache.get("SOUSA_ONLINE_MAP");
      const map = raw ? JSON.parse(raw) : {};
      map[user] = agora;

      const online = [];
      for (const nome in map) {
        if (agora - map[nome] <= 90000) online.push(nome);
        else delete map[nome];
      }
      cache.put("SOUSA_ONLINE_MAP", JSON.stringify(map), 21600);
      return jsonOut({ ok: true, online: online });
    }

    if (action === "messenger_send") {
      const from = String(data.from || "Visitante").trim();
      const to = String(data.to || "Bate-papo geral").trim();
      const msg = String(data.message || "").trim();
      if (msg) {
        const ss = SpreadsheetApp.getActiveSpreadsheet();
        if (ss) {
          const sheet = ss.getSheetByName("Mensagens") || ss.insertSheet("Mensagens");
          sheet.appendRow([new Date(), from, to, msg]);
        }
      }
      return jsonOut({ ok: true, from: from, to: to });
    }

    const nome = String(data.user || "Visitante").trim();
    const h = new Date().getHours();
    const saudacao = h < 12 ? "Bom dia" : (h < 18 ? "Boa tarde" : "Boa noite");
    return jsonOut({
      ok: true,
      reply: saudacao + ", " + nome + ". É uma honra servi-lo na SOUSA Sphere. Sua mensagem foi devidamente recebida."
    });
  } catch (err) {
    return jsonOut({ ok: false, error: String(err) });
  }
}

function jsonOut(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
