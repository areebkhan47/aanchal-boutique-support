import os
import re
import requests
from backend.tests.test_draft import client
from groq import Groq

# AI provider configuration
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:1.5b"

# Groq configuration
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def validate_reply(reply):
    if not isinstance(reply, str) or not reply.strip():
        return False

    words = reply.split()

    if len(words) < 30:
        return False

    if re.search(r"\[[^\]]*\]", reply):
        return False

    if re.search(r"(?im)^\s*Dear\s*,?\s*$", reply):
        return False

    unsafe_phrases = [
        "your exchange is approved",
        "your refund is approved",
        "we guarantee a refund",
        "we guarantee an exchange",
        "we will exchange your dress",
        "we will replace your dress",
        "we will refund your money",
        "your refund will be processed",
        "we will arrange a replacement",
        "we will arrange an exchange",
        "ensure you receive a refund",
    ]

    reply_lower = reply.lower()

    for phrase in unsafe_phrases:
        if phrase in reply_lower:
            return False

    return True


def build_prompt(customer_message):
    return f"""
You are a professional customer support representative
for Aanchal Boutique.

Customer message:
{customer_message}

Write a polite, empathetic and professional reply of
40 to 50 words.

Rules:
Start with Hello! or Thank you for contacting us.
Acknowledge the customer's specific concern.
Apologize when appropriate.
Ask for the order number if necessary.
Explain that our team can review the request.
Never approve or promise refunds, exchanges or replacements.
Never invent customer details or company policies.
Do not claim any action has already been taken.
Do not use placeholders, subject lines or signatures.
Never invent order status or shipping information.
Never claim an order is shipped, cancelled or approved unless explicitly stated.
Never promise refunds, exchanges or returns.
Write complete sentences.
Finish the reply naturally.

Return only the reply.
"""


def generate_with_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "10m",
            "options": {
                "temperature": 0.2,
                "num_predict": 100
            }
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json().get("response", "").strip()


def generate_with_groq(prompt):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is missing.")

    client = Groq(api_key=api_key, timeout=60)

    completion = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                "You are a professional and careful "
                "customer support representative."
            )
            },
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0.2,
    max_completion_tokens=500,
    include_reasoning=False,
    reasoning_effort="low"
    )

    reply = completion.choices[0].message.content

    if not reply:
        raise ValueError("Groq returned an empty reply.")

    return reply.strip()


def generate_reply(customer_message):
    if not customer_message or not customer_message.strip():
        raise ValueError("Customer message cannot be empty.")

    prompt = build_prompt(customer_message)

    for attempt in range(3):

        if AI_PROVIDER == "ollama":
            reply = generate_with_ollama(prompt)

        elif AI_PROVIDER == "groq":
            reply = generate_with_groq(prompt)

        else:
            raise ValueError(
                f"Unsupported AI provider: {AI_PROVIDER}"
            )

        reply = re.sub(
            r"\[(?:Customer Name|Customer|Name|Order Number)\]",
            "",
            reply,
            flags=re.IGNORECASE
        ).strip()

        if validate_reply(reply):
            return reply

        print(
        f"Attempt {attempt + 1}: Reply rejected. "
        f"Word count: {len(reply.split())}. "
        f"Empty: {not bool(reply.strip())}. "
        f"Placeholder: {bool(re.search(r'\[[^\]]*\]', reply))}"
        )

    raise ValueError(
        "Could not generate an acceptable reply after 3 attempts."
    )