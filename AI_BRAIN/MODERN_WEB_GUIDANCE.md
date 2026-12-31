# [BRAIN-CAPSULE] MOTOR DE ENGENHARIA WEB MODERNA (MWG-CORE)
# Origem: Google Chrome Devs (Modern Web Guidance)
# Integracao: SOUSA 2.0 / Padrao 0800 / Anti-Slop Web

## 1. DIRETIVAS PETREAS DE INTERFACE (HTML5/CSS MODERNOS)
- Janelas Modais e Dialogos: Proibido uso de divs simuladas com z-index arbitrario. Obrigatorio o uso de <dialog> nativo com metodo .showModal() e estilizacao via ::backdrop.
- Tooltips, Menus e Popups: Priorizar a Popover API nativa (popover="auto") associada ao CSS Anchor Positioning (anchor-name, position-anchor, position-try-fallbacks), eliminando dependencias externas de calculo de coordenadas.
- Acordeoes e Colapsaveis: Uso estrito de <details name="grupo"> e <summary> para acordeoes exclusivos nativos sem dependencia de JavaScript.
- Responsividade de Componentes: Substituir Media Queries rigidas de viewport por Container Queries (container-type: inline-size e @container) para desacoplamento real de componentes.

## 2. DIRETIVAS DE DESEMPENHO & CORE WEB VITALS
- Otimizacao de INP (Interaction to Next Paint):
  - Quebra obrigatoria de tarefas longas (>50ms) usando await scheduler.yield() em navegadores modernos ou fallback via MessageChannel.
  - Priorizacao de atualizacoes de interface atraves de requestAnimationFrame() e requestIdleCallback().
- Otimizacao de LCP e Navegacao Instantanea:
  - Implementacao de Speculation Rules API via <script type="speculationrules"> para pre-renderizacao preditiva em hover e pre-busca de rotas criticas.
  - Uso de content-visibility: auto em listas longas e secoes abaixo da dobra para diferir o custo de layout.

## 3. IDENTIDADE E SEGURANCA DETERMINISTICA
- Autenticacao: Preferencia para fluxos de credenciais biometricas e Passkeys nativas com a API WebAuthn (navigator.credentials.create e navigator.credentials.get com mediation: 'conditional').
- Content Security Policy (CSP): Emprego de arquitetura baseada em hashes/nonces criptograficos, evitando estritamente 'unsafe-inline'.

## 4. REGRA DE OPERACAO DOS AGENTES (AUDITORIA ANTES DO COMMIT)
Todo codigo gerado para a web pelos agentes deve ser validado contra o Baseline atual. Recursos sem suporte universal estavel devem conter fallback explicito via @supports no CSS ou feature detection no JS.
