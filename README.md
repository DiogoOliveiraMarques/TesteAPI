# TesteAPI — Chat Interativo com Claude (Anthropic SDK)

Mini projeto de teste para validar a integração com a API da Anthropic (Claude) através de um proxy Azure, utilizando o Anthropic Python SDK.

## O que faz

Um chatbot interativo em terminal que mantém contexto de conversa (multi-turn). Permite conversar com o modelo Claude diretamente na linha de comandos.

## Stack

- **Python 3**
- **Anthropic Python SDK** (`anthropic`)
- **python-dotenv** — gestão de variáveis de ambiente

## Setup

1. Instalar dependências:

```bash
pip install anthropic python-dotenv
```

2. Criar um ficheiro `.env` na raiz do projeto:

```env
ANTHROPIC_API_KEY=<a-tua-api-key>
ANTHROPIC_BASE_URL=<url-do-endpoint>
```

3. Executar:

```bash
python chat.py
```

4. Escreve `sair` para terminar a conversa.

## Estrutura

| Ficheiro | Descrição |
|---|---|
| `chat.py` | Script principal — loop de chat interativo com a API |
| `LLMAPI.md` | Documentação de referência dos endpoints e SDKs suportados |
| `.env` | Variáveis de ambiente (API key + base URL) — **não versionado** |
| `.gitignore` | Exclui `.env` e ficheiros de cache |

## Notas

- O modelo utilizado é o `claude-sonnet-4-6` (configurável em `chat.py`).
- O endpoint passa por um proxy Azure (`cst-ai-proxy.azurewebsites.net`), não pela API direta da Anthropic.
- O histórico de mensagens é mantido em memória durante a sessão, permitindo conversas com contexto.
