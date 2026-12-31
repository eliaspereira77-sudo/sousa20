const { default: makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const qrcode = require('qrcode-terminal');
const pino = require('pino');
const fs = require('fs');
const path = require('path');
const os = require('os');

function carregarCofre() {
    const rotas = [
        path.join(process.cwd(), 'SOUSA_COFRE_CHAVES.json'),
        path.join(process.cwd(), '..', 'SOUSA_COFRE_CHAVES.json'),
        path.join(os.homedir(), 'Desktop', 'SOUSA_COFRE_CHAVES.json'),
        path.join(os.homedir(), 'Downloads', 'SOUSA_COFRE_CHAVES.json'),
        path.join(os.homedir(), 'SOUSA_COFRE_CHAVES.json')
    ];
    for (const r of rotas) {
        if (fs.existsSync(r)) {
            try {
                return JSON.parse(fs.readFileSync(r, 'utf8').replace(/^\uFEFF/, ''));
            } catch (e) {}
        }
    }
    return null;
}

const cofre = carregarCofre();

async function consultarIA(texto) {
    if (!cofre || !cofre.openrouter) return '⚠️ [SOUSA_GUARDIAN] Cofre não acessível no sistema.';
    const contrato = cofre.openrouter;
    const chave = contrato.api_key || contrato.key || contrato;
    const endpoint = contrato.endpoint || 'https://openrouter.ai/api/v1/chat/completions';
    const modelo = contrato.modelo_padrao || 'meta-llama/llama-3.3-70b-instruct:free';

    try {
        const res = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Authorization': `Bearer ${chave}`, 'Content-Type': 'application/json' },
            body: JSON.stringify({
                model: modelo,
                messages: [
                    { role: 'system', content: 'Você é a SOUSA IA, copiloto do ecossistema SOUSA 2.0 de Elias Pereira de Sousa. Responda de forma ágil, prática e direta para leitura na tela do celular.' },
                    { role: 'user', content: texto }
                ],
                temperature: 0.7,
                max_tokens: 800
            })
        });
        const d = await res.json();
        return d.choices?.[0]?.message?.content || 'Sem resposta disponível.';
    } catch (e) {
        return '⚠️ Erro interno de comunicação.';
    }
}

async function iniciar() {
    const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys');
    const sock = makeWASocket({
        auth: state,
        printQRInTerminal: true,
        logger: pino({ level: 'silent' }),
        browser: ['SOUSA Copilot', 'Chrome', '1.0.0']
    });

    sock.ev.on('creds.update', saveCreds);

    sock.ev.on('connection.update', (u) => {
        if (u.qr) {
            console.log('\n======================================================');
            console.log('📌 ESCANEIE O QR CODE COM SEU WHATSAPP (Aparelhos Conectados):');
            console.log('======================================================\n');
            qrcode.generate(u.qr, { small: true });
        }
        if (u.connection === 'close') {
            if (u.lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut) iniciar();
        } else if (u.connection === 'open') {
            console.log('\n======================================================');
            console.log('🚀 [SOUSA IA] WHATSAPP CONECTADO E SINCRONIZADO!');
            console.log('🛡️ Autenticação: 100% blindada via Cofre');
            console.log('💡 DICA: Envie uma mensagem na conversa "Você" no celular!');
            console.log('======================================================\n');
        }
    });

    sock.ev.on('messages.upsert', async (m) => {
        const msg = m.messages[0];
        if (!msg || !msg.message || msg.key.remoteJid === 'status@broadcast') return;

        const remetente = msg.key.remoteJid;
        const ehDoFundador = msg.key.fromMe;
        let texto = msg.message.conversation || msg.message.extendedTextMessage?.text || '';
        texto = texto.trim();
        if (!texto) return;

        const ehChatProprio = ehDoFundador && (remetente.includes('@s.whatsapp.net') || remetente.endsWith('@c.us'));
        const temGatilho = texto.toLowerCase().startsWith('!ia') || texto.toLowerCase().startsWith('sousa');

        if ((ehDoFundador && (ehChatProprio || temGatilho)) || (!ehDoFundador && temGatilho)) {
            const comando = texto.replace(/^(!ia|sousa)/i, '').trim();
            if (comando) {
                await sock.sendPresenceUpdate('composing', remetente);
                const resp = await consultarIA(comando);
                await sock.sendPresenceUpdate('paused', remetente);
                await sock.sendMessage(remetente, { text: resp }, { quoted: msg });
            }
        }
    });
}

iniciar();
