# AI Foundry — LLM Quick Start

**Endpoint:** `https://cst-ai-proxy.azurewebsites.net/api/anthropic`
**API Key:** `<YOUR_API_KEY>`
**Supported models:** `claude-sonnet-4-6`, `claude-opus-4-6`, `gpt-4o-mini`

---

## Python — Anthropic SDK

```bash
pip install anthropic
```

```python
import anthropic

client = anthropic.Anthropic(
    api_key="<YOUR_API_KEY>",
    base_url="https://cst-ai-proxy.azurewebsites.net/api/anthropic",
)

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(message.content[0].text)
```

---

## Node.js / TypeScript — Anthropic SDK

```bash
npm install @anthropic-ai/sdk
```

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic({
  apiKey: "<YOUR_API_KEY>",
  baseURL: "https://cst-ai-proxy.azurewebsites.net/api/anthropic",
});

const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(message.content[0].text);
```

---

## Python — LangChain

```bash
pip install langchain-anthropic
```

```python
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    anthropic_api_key="<YOUR_API_KEY>",
    anthropic_api_url="https://cst-ai-proxy.azurewebsites.net/api/anthropic",
)

response = llm.invoke([HumanMessage(content="Hello!")])
print(response.content)
```

---

> Keep your API key secret. Rotate it from the dashboard if it is ever exposed.
