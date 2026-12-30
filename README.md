# Site — Dashboard da Operação MBWMP 2026

Site estático (um único `index.html`) hospedado no **GitHub Pages**.

- **URL pública:** https://leandrocontador.github.io/mbwmp/
- **Fonte do conteúdo:** `..\ADV MBWMP\Financeiro\Dashboard_Operacao_MBWMP_2026.html`
  (o `index.html` deste repositório é uma cópia desse arquivo)

## Como atualizar o site

1. Gere/atualize o dashboard normalmente (arquivo em `ADV MBWMP\Financeiro\Dashboard_Operacao_MBWMP_2026.html`).
2. Rode o script:

   ```powershell
   .\publicar.ps1
   ```

   Ele copia o dashboard, **aplica o tratamento de dados** (`anonimizar.py`), faz commit e push. O GitHub Pages republica sozinho em ~1 minuto.

## Tratamento de dados (privacidade)

O dashboard de origem contém nomes completos reais. O script `anonimizar.py` roda automaticamente antes de cada publicação e substitui:

- **Sócios** → só o sobrenome (Pimentel, Machado, Brito, Will, Macedo)
- **Clientes pessoa física** → sobrenome do sócio responsável (ou "Cliente" quando o sócio não é identificado)
- **Terceiros pessoa física** → papel (Locador, Estagiário, Fornecedor, Assessoria de comunicação, Prestador de T.I.)
- **Empresas e órgãos** → mantidos (PARAWARA, ISA, Receita Federal, etc.)

Se um cliente/terceiro novo aparecer no dashboard, adicione a regra dele em `anonimizar.py` — o script **falha e aborta a publicação** se detectar nome pessoal conhecido não tratado, para nunca expor dado pessoal por engano.

## Configuração inicial (feita uma vez)

- Login: `gh auth login`
- Repositório criado com `gh repo create` e Pages ativado no branch `main`.

Antes ficava no Netlify (upload manual, drag-and-drop). Agora a atualização é um comando só.
