const { default: makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const pino = require('pino');
const fs = require('fs');
const path = require('path');
const os = require('os');
require('dotenv').config();

function carregarCofre() {
    const rotas = [
        path.join(process.cwd(), 'SOUSA_COFRE_CHAVES.json'),
        path.join(process.cwd(), '..', 'SOUSA_COFRE_CHAVES.json'),
        path.join(os.homedir(), 'Desktop', 'SOUSA_COFRE_CHAVES.json'),
        path.join(os.homedir(), 'SOUSA_COFRE_CHAVES.json')
    ];
    for (const r of rotas) {
        if (fs.existsSync(r)) {
            try { return JSON.parse(fs.readFileSync(r, 'utf8').replace(/^\uFEFF/, '')); } catch (e) {}
        }
    }
    return null;
}

const cofre = carregarCofre();
const chave = process.env.OPENROUTER_API_KEY || cofre?.openrouter?.api_key || cofre?.openrouter?.key || cofre?.openrouter || cofre?.OPENROUTER_API_KEY;
const modelo = cofre?.openrouter?.modelo_padrao || 'meta-llama/llama-3.3-70b-instruct:free';

console.log(`🔐 Cofre ativo. Modelo: ${modelo}`);

async function consultarIA(texto) {
    try {
        console.log(`🤖 Chamando OpenRouter para: "${texto}"`);
        const res = await fetch('https://openrouter.ai/api/v1/chat/completions', {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${chave}`,
                'Content-Type': 'application/json',
                'HTTP-Referer': 'https://sousa20.local',
                'X-Title': 'SOUSA IA WhatsApp'
            },
            body: JSON.stringify({
                model: modelo,
                messages: [
                    { role: 'system', content: 'Você é a SOUSA IA, copiloto inteligente do SOUSA 2.0 de Elias Pereira de Sousa. Responda com dinamismo e concisão para WhatsApp.' },
                    { role: 'user', content: texto }
                ],
                max_tokens: 600
            })
        });
        const data = await res.json();
        return data.choices?.[0]?.message?.content || 'Não obtive resposta da IA.';
    } catch (e) {
        console.error('Erro na IA:', e.message);
        return '⚠️ Erro temporário de comunicação com a IA.';
    }
}

const processadas = new Set();

async function iniciar() {
    const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys');
    const sock = makeWASocket({
        auth: state,
        logger: pino({ level: 'silent' }),
        browser: ['SOUSA Copilot', 'Chrome', '1.0.0']
    });

    sock.ev.on('creds.update', saveCreds);

    sock.ev.on('connection.update', (u) => {
        if (u.connection === 'close') {
            if (u.lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut) iniciar();
        } else if (u.connection === 'open') {
            console.log('\n======================================================');
            console.log('🚀 [SOUSA IA] ONLINE E PRONTO NO CHAT "VOCÊ"!');
            console.log('======================================================\n');
        }
    });

    sock.ev.on('messages.upsert', async (m) => {
        for (const msg of m.messages) {
            if (!msg.message || msg.key.remoteJid === 'status@broadcast') continue;

            const id = msg.key.id;
            if (processadas.has(id)) continue;
            processadas.add(id);

            const texto = msg.message.conversation || 
                          msg.message.extendedTextMessage?.text || 
                          msg.message.ephemeralMessage?.message?.extendedTextMessage?.text ||
                          msg.message.ephemeralMessage?.message?.conversation || '';

            if (!texto.trim()) continue;

            console.log(`\n⚡ [ZAP DETECTOU MENSAGEM]: "${texto}"`);
            
            // Simula digitando
            await sock.sendPresenceUpdate('composing', msg.key.remoteJid);
            const resposta = await consultarIA(texto);
            await sock.sendPresenceUpdate('paused', msg.key.remoteJid);

            // Responde direto no chat
            await sock.sendMessage(msg.key.remoteJid, { text: resposta });
            console.log(`📤 Resposta enviada com sucesso de volta para o Zap!\n`);
        }
    });
}

iniciar();
