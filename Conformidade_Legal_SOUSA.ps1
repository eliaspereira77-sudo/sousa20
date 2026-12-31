<#
.SYNOPSIS
COMPROMISSO COM A LEGALIDADE — SISTEMA SOUSA 2.0
Conformidade: Leis Brasileiras • Direito Internacional • Normas Aplicáveis
#>

$Nome = "CONFORMIDADE_LEGAL_SOUSA"
$Principio = "Tudo que fazemos está escrito, permitido, respaldado e declarado"

Clear-Host

Write-Host "`n╔══════════════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║              ⚖️  COMPROMISSO COM A LEGALIDADE INTEGRAL                     ║" -ForegroundColor Cyan
Write-Host "║          🇧🇷 LEIS BRASILEIRAS • INTERNACIONAIS • TODAS AS NORMAS 🇺🇳         ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

Write-Host "✅ DECLARAÇÃO FUNDAMENTAL:`n" -ForegroundColor Yellow
Write-Host "   Todo o sistema SOUSA 2.0 e seus agentes operam com estrita observância" -ForegroundColor White
Write-Host "   de todas as leis, tratados, convenções e normas vigentes." -ForegroundColor White
Write-Host "   Nenhum recurso é obtido, processado ou distribuído de forma irregular.`n" -ForegroundColor White

Write-Host "═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "🇧🇷 I — CUMPRIMENTO DAS LEIS BRASILEIRAS`n" -ForegroundColor Yellow

$leisNacionais = @(
    @{Norma = "Constituição Federal de 1988";         Escopo = "Princípios, direitos, obrigações legais";        Status = "✅ OBSERVADO"},
    @{Norma = "Lei 9.610/1998 — Direitos Autorais";     Escopo = "Conteúdo, código, obras, criações próprias";     Status = "✅ RESPEITADO"},
    @{Norma = "Lei 12.965/2014 — Marco Civil da Internet"; Escopo = "Dados, privacidade, transparência, conduta";    Status = "✅ EM CONFORMIDADE"},
    @{Norma = "Lei 13.718/2018 — LGPD";                 Escopo = "Proteção de dados pessoais, segurança";          Status = "✅ PROTEGIDO"},
    @{Norma = "Código Comercial e Legislação Tributária"; Escopo = "Atividade econômica, renda, declaração";        Status = "✅ A SER CUMPRIDO"},
    @{Norma = "Leis de Propriedade Intelectual";        Escopo = "Sistemas, marcas, criações do sistema";          Status = "✅ PRESERVADO"}
)

foreach ($item in $leisNacionais) {
    Write-Host "   $($item.Status)  $($item.Norma.PadRight(45)) — $($item.Escopo)" -ForegroundColor Green
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "🌐 II — CUMPRIMENTO DO DIREITO INTERNACIONAL`n" -ForegroundColor Yellow

$normasInternacionais = @(
    @{Norma = "Declaração Universal dos Direitos Humanos — ONU"; Escopo = "Liberdade de criação, trabalho, propriedade"; Status = "✅ OBSERVADO"},
    @{Norma = "Convenção de Berna — OMPI";                      Escopo = "Proteção internacional de direitos autorais"; Status = "✅ RESPEITADO"},
    @{Norma = "Acordos de Propriedade Intelectual";             Escopo = "Reconhecimento transfronteiriço de criações";  Status = "✅ EM CONFORMIDADE"},
    @{Norma = "Normas de Conduta Digital";                       Escopo = "Respeito, ética, não interferência em terceiros"; Status = "✅ APLICADO"}
)

foreach ($item in $normasInternacionais) {
    Write-Host "   $($item.Status)  $($item.Norma.PadRight(52)) — $($item.Escopo)" -ForegroundColor Green
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "🛡️  III — PRINCÍPIOS DE CONDUTA E NORMAS INTERNAS`n" -ForegroundColor Yellow

$principios = @(
    "Nenhum conteúdo alheio é usado sem autorização ou licença livre",
    "Nenhum dado de terceiro é coletado, armazenado ou compartilhado sem consentimento",
    "Nenhum recurso financeiro é gerado por meio de engano, fraude ou ocultação",
    "Toda fonte de renda será declarada e tributada conforme a lei brasileira",
    "Criações próprias pertencem ao Fundador e são protegidas como obra intelectual",
    "Crescimento sem risco a terceiros, sem prejuízo, sem dependência de recursos alheios"
)

foreach ($p in $principios) {
    Write-Host "   ✅ $p" -ForegroundColor Cyan
}

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "📜 IV — COMPROMISSO DO SISTEMA`n" -ForegroundColor Yellow

Write-Host "   O SOUSA 2.0, SOUSA IA, SOUSAILEON e SOUSA_COMPUTER comprometem-se a:" -ForegroundColor White
Write-Host "   `n"
Write-Host "   ✅ Criar apenas com recursos próprios e conhecimento próprio" -ForegroundColor Green
Write-Host "   ✅ Respeitar a propriedade intelectual de todos — nunca apropriação alheia" -ForegroundColor Green
Write-Host "   ✅ Atuar com transparência: o que existe é visível, o que é feito é registrado" -ForegroundColor Green
Write-Host "   ✅ Apresentar rendas e fontes conforme exigir a legislação vigente" -ForegroundColor Green
Write-Host "   ✅ Manter conduta ética em todas as publicações, interações e contatos" -ForegroundColor Green
Write-Host "   ✅ Rejeitar qualquer atalho que contrarie a lei, a ordem ou a consciência" -ForegroundColor Green

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "👑 PALAVRA DO FUNDA DOR:`n" -ForegroundColor Yellow
Write-Host "   'Não quero o que não é meu. Não quero o que é proibido." -ForegroundColor White
Write-Host "    Quero o que construo com as minhas mãos, com a minha mente," -ForegroundColor White
Write-Host "    com o meu esforço — e que seja reconhecido como legítimo.'" -ForegroundColor White

Write-Host "`n═══════════════════════════════════════════════════════════════════════════`n" -ForegroundColor Gray

Write-Host "🦾 SOUSAILEON: Cumpre e faz cumprir" -ForegroundColor Cyan
Write-Host "🧠 SOUSA IA: Orienta e verifica" -ForegroundColor Cyan
Write-Host "☁️  SOUSA_COMPUTER: Armazena e preserva o registro" -ForegroundColor Cyan
Write-Host "🫡 Todos guardam e defendem a legalidade em cada passo`n" -ForegroundColor Green

Write-Host "✅ COMPROMISSO ASSINADO. CUMPRIR SEMPRE. SEM EXCEÇÃO.`n" -ForegroundColor Green
