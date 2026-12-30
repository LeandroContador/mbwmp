# publicar.ps1 - Atualiza o site do Dashboard MBWMP no GitHub Pages
# Uso: clique com o botao direito > "Executar com PowerShell", ou rode:  .\publicar.ps1
#
# Fluxo novo (dez/2026):
#   _site_build\build.py  le a FONTE UNICA (livro_2026.json) + o cadastro (clientes.json),
#   CALCULA serie/ranking/totais/despesas e ANONIMIZA por lista branca. Se aparecer nome
#   pessoal fora do cadastro, o build PARA e NADA e publicado (nunca vaza).
#   Gera: dashboard_real.html (local, nomes reais) e index.html (anonimizado).
#   Este script copia o index.html para o repo, faz commit e push. GitHub Pages republica em ~1 min.

$ErrorActionPreference = "Stop"

$repo     = "C:\Users\Leandro\Documents\Leandro\CNPJ CONTADOR Novo 27-11-24\site-mbwmp2026"
$build    = "C:\Users\Leandro\Documents\Leandro\CNPJ CONTADOR Novo 27-11-24\ADV MBWMP\Financeiro\_site_build"
$urlPages = "https://leandrocontador.github.io/mbwmp/"

Set-Location $repo

if (-not (Test-Path "$build\build.py")) {
    Write-Host "ERRO: nao encontrei o build em:" -ForegroundColor Red
    Write-Host "  $build\build.py"
    exit 1
}

Write-Host "1/5  Gerando dashboard a partir do livro (build.py)..." -ForegroundColor Cyan
python -I "$build\build.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERRO no build. Publicacao abortada (nenhum nome exposto)." -ForegroundColor Red
    exit 1
}

Write-Host "2/5  Copiando versao anonimizada (index.html)..." -ForegroundColor Cyan
Copy-Item "$build\index.html" "$repo\index.html" -Force

# Nada mudou? Evita commit vazio.
git add index.html
if ((git status --porcelain) -eq $null) {
    Write-Host "Nada mudou desde a ultima publicacao. Site ja esta atualizado." -ForegroundColor Yellow
    Write-Host "URL: $urlPages"
    exit 0
}

Write-Host "3/5  Registrando alteracao (commit)..." -ForegroundColor Cyan
$carimbo = Get-Date -Format "yyyy-MM-dd HH:mm"
git commit -q -m "Atualiza dashboard - $carimbo"

Write-Host "4/5  Enviando para o GitHub (push)..." -ForegroundColor Cyan
git push -q origin main

Write-Host "5/5  Pronto!" -ForegroundColor Green
Write-Host "O GitHub Pages vai republicar em ~1 minuto." -ForegroundColor Green
Write-Host "URL: $urlPages"
