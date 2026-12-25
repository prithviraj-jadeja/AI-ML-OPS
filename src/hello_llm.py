import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": "You are a concise data operations assistant."},
        {"role": "user", "content": "Give me 3 KPIs a Sydney retail manager should track weekly."},
    ],
    temperature=0.3,
)

print(response.choices[0].message.content)
print("\nTokens used:", response.usage.total_tokens)

