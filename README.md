# Site — Dashboard da Operação MBWMP 2026

Site estático (um único `index.html`) hospedado no **GitHub Pages**.

- **URL pública:** https://leandrocontador.github.io/mbwmp2026/
- **Fonte do conteúdo:** `..\ADV MBWMP\Financeiro\Dashboard_Operacao_MBWMP_2026.html`
  (o `index.html` deste repositório é uma cópia desse arquivo)

## Como atualizar o site

1. Gere/atualize o dashboard normalmente (arquivo em `ADV MBWMP\Financeiro\Dashboard_Operacao_MBWMP_2026.html`).
2. Rode o script:

   ```powershell
   .\publicar.ps1
   ```

   Ele copia o dashboard, faz commit e push. O GitHub Pages republica sozinho em ~1 minuto.

## Configuração inicial (feita uma vez)

- Login: `gh auth login`
- Repositório criado com `gh repo create` e Pages ativado no branch `main`.

Antes ficava no Netlify (upload manual, drag-and-drop). Agora a atualização é um comando só.
