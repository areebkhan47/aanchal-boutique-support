import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

prompt = """
You are a customer support representative for Aanchal Boutique.

Write a friendly, empathetic and professional customer reply.

Customer message:
My dress is too small. Can I exchange it?

Instructions:
- Acknowledge the sizing problem.
- Apologize for the inconvenience.
- Ask for the customer's order number.
- Explain that our support team will review the request.
- Do not say an exchange or refund is approved or guaranteed.
- Do not invent company policies.
- Do not suggest return or shipping procedures.
- Do not use numbered lists.
- Write between 35 and 60 words.
- Return only the customer-facing reply.

Begin your response:
Hello! Thank you for contacting Aanchal Boutique.
"""

response = requests.post(
    OLLAMA_URL,
    json={
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_predict": 100
        }
    },
    timeout=120
)

response.raise_for_status()

reply = response.json()["response"]

print("\nGenerated Reply:\n")
print(reply)