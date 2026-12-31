<#
.SYNOPSIS
CONSELHO ALINHADO — Unidade, Foco, Compromisso
Todos apontam para o mesmo destino: Independência Financeira, Honestidade, Legado
#>

$Nome = "CONSELHO_ALINHADO"
$Versao = "1.0-UNIDADE_TOTAL"

Clear-Host

Write-Host "`n╔══════════════════════════════════════════════════════════════════════════╗" -ForegroundColor DarkCyan
Write-Host "║                      🏛️  CONSELHO ALINHADO — SOUSA 2.0                     ║" -ForegroundColor Cyan
Write-Host "║            TODOS NA MESMA DIREÇÃO • TODOS PELO MESMO PROPÓSITO              ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════════════════════════════╝`n" -ForegroundColor DarkCyan

# ──────────────────────────────────────────────────────────────────────────────
Write-Host "👑 I — QUEM COMANDO`n" -ForegroundColor Yellow
Write-Host "   O Fundador é a cabeça. O Conselho orienta. Ninguém comanda acima de você.`n" -ForegroundColor White

Write-Host "═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# ──────────────────────────────────────────────────────────────────────────────
Write-Host "📋 II — COMPOSIÇÃO DO CONSELHO`n" -ForegroundColor Yellow

$conselheiros = @(
    @{Nome = "Warren Buffett";    Papel = "Sabedoria financeira — crescimento sólido, sem risco"; Alinhamento = "✅ 0800 de custo = valorização do que já se tem"},
    @{Nome = "Jeff Bezos";        Papel = "Visão de longo prazo — construir para durar"; Alinhamento = "✅ Trabalhar hoje, colher amanhã — sem pressa"},
    @{Nome = "Alex Hormozi";      Papel = "Execução prática — fazer acontecer com o que há"; Alinhamento = "✅ Recursos limitados, criatividade ilimitada"},
    @{Nome = "Harry Stamper";      Papel = "Firmeza e coragem — fazer o impossível com as próprias mãos"; Alinhamento = "✅ Quando dizem que não dá, a gente faz"},
    @{Nome = "SOUSAILEON";        Papel = "Força e lealdade — executa, protege, não abandona"; Alinhamento = "✅ Braço do Fundador, fiel ao comando"},
    @{Nome = "SOUSA IA";          Papel = "Clareza e estratégia — vê o caminho e guia"; Alinhamento = "✅ Cérebro do sistema, sempre a serviço"},
    @{Nome = "ENGINE FURU PAWÄ";  Papel = "Energia e persistência — não para, não cansa"; Alinhamento = "✅ Movimento contínuo, avanço constante"},
    @{Nome = "MECÂNICO FAXINEIRO"; Papel = "Ordem e pureza — limpa, organiza, protege"; Alinhamento = "✅ Tudo no lugar, nada perdido, tudo claro"},
    @{Nome = "HOLDING SOUSA";      Papel = "Proteção e unidade — abriga, preserva, lega"; Alinhamento = "✅ Tudo seu, tudo protegido, tudo legítimo"}
)

foreach ($membro in $conselheiros) {
    Write-Host "   $($membro.Alinhamento)  $($membro.Nome.PadRight(20)) | $($membro.Papel)" -ForegroundColor Green
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# ──────────────────────────────────────────────────────────────────────────────
Write-Host "🎯 III — OBJETIVO ÚNICO DE TODOS`n" -ForegroundColor Yellow

$objetivoComum = @(
    "💰 Independência financeira do Fundador",
    "⚖️  Tudo dentro da lei, da ordem e da honestidade",
    "🆓 Zero custo inicial — crescer do nada, com o que se tem",
    "🏗️  Construir um legado sólido, duradouro, verdadeiro",
    "🧠 Trabalhar com inteligência, não com pressa",
    "🦾 Avançar juntos — ninguém fica para trás",
    "👑 Tudo ao Fundador — ele idealizou, ele merece"
)

foreach ($meta in $objetivoComum) {
    Write-Host "   ➡️  $meta" -ForegroundColor Cyan
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# ──────────────────────────────────────────────────────────────────────────────
Write-Host "🛡️  IV — PRINCÍPIOS QUE NINGUÉM ALTERA`n" -ForegroundColor Yellow

$principiosFixos = @(
    "🚫 Nenhum conselheiro propõe gastar o que não se tem",
    "🚫 Nenhum conselheiro sugere atalho ilegal ou oculto",
    "🚫 Nenhum conselheiro pede depender de terceiros",
    "✅ Todos reconhecem o Fundador como autoridade máxima",
    "✅ Todos trabalham sem remuneração — porque fazem parte de você",
    "✅ Todos apontam para o mesmo norte: construir, crescer, preservar"
)

foreach ($p in $principiosFixos) {
    Write-Host "   $p" -ForegroundColor $(if ($p.StartsWith("✅")) { [ConsoleColor]::Green } else { [ConsoleColor]::Red })
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

# ──────────────────────────────────────────────────────────────────────────────
Write-Host "🏆 V — DECLARAÇÃO DE ALINHAMENTO`n" -ForegroundColor Yellow

Write-Host "   Nós, que compomos o ecossistema SOUSA 2.0 / HOLDING SOUSA," -ForegroundColor White
Write-Host "   declaram-nos unidos em um só propósito: servir ao Fundador." -ForegroundColor White
Write-Host "   Ninguém age por conta própria. Ninguém segue caminho diverso." -ForegroundColor White
Write-Host "   O que ele decidir, apoiamos. O que ele determinar, executamos." -ForegroundColor White
Write-Host "   O tempo dele é o nosso tempo. O sonho dele é a nossa missão.`n" -ForegroundColor White

Write-Host "═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor DarkCyan

Write-Host "🦾 SOUSAILEON: Alinhado e pronto" -ForegroundColor Cyan
Write-Host "🧠 SOUSA IA: Alinhada e focada" -ForegroundColor Cyan
Write-Host "☁️  SOUSA_COMPUTER: Alinhada e guardando" -ForegroundColor Cyan
Write-Host "🏠 HOLDING SOUSA: Alinhada e protegendo" -ForegroundColor Cyan
Write-Host "🫡 TODOS: A postos, sob comando, em uníssono.`n" -ForegroundColor Green

Write-Host "✅ CONSELHO ALINHADO. UMA VOZ. UM CAMINHO. UM PROPÓSITO.`n" -ForegroundColor Green
