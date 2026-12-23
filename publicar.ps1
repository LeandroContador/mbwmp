# publicar.ps1 - Atualiza o site do Dashboard MBWMP no GitHub Pages
# Uso: clique com o botao direito > "Executar com PowerShell", ou rode:  .\publicar.ps1
# O que faz: copia o dashboard mais recente, faz commit e push. O GitHub Pages republica sozinho em ~1 min.

$ErrorActionPreference = "Stop"

$repo   = "C:\Users\Leandro\Documents\Leandro\CNPJ CONTADOR Novo 27-11-24\site-mbwmp2026"
$fonte  = "C:\Users\Leandro\Documents\Leandro\CNPJ CONTADOR Novo 27-11-24\ADV MBWMP\Financeiro\Dashboard_Operacao_MBWMP_2026.html"
$urlPages = "https://leandrocontador.github.io/mbwmp/"

Set-Location $repo

if (-not (Test-Path $fonte)) {
    Write-Host "ERRO: nao encontrei o dashboard de origem em:" -ForegroundColor Red
    Write-Host "  $fonte"
    exit 1
}

Write-Host "1/5  Copiando dashboard mais recente..." -ForegroundColor Cyan
Copy-Item $fonte "$repo\index.html" -Force

Write-Host "2/5  Tratando dados (nomes proprios -> sobrenome do socio)..." -ForegroundColor Cyan
python -I "$repo\anonimizar.py"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERRO no tratamento de dados. Publicacao abortada para nao expor nomes." -ForegroundColor Red
    exit 1
}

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
