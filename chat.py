import os
import sys
from dotenv import load_dotenv
import anthropic

sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    base_url=os.getenv("ANTHROPIC_BASE_URL"),
)

messages = []

print("=== Chat API Test ===")
print("Escreve 'sair' para terminar.\n")

while True:
    user_input = input("Tu: ").strip()
    if not user_input:
        continue
    if user_input.lower() == "sair":
        print("Adeus!")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            messages=messages,
        )
        assistant_text = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_text})
        print(f"\nClaude: {assistant_text}\n")
    except Exception as e:
        print(f"\nErro: {e}\n")
        messages.pop()  # remove a mensagem do user que falhou
