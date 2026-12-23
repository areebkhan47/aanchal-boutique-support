import re
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"


def validate_reply(reply):
    if not isinstance(reply, str) or not reply.strip():
        return False

    words = reply.split()

    if len(words) < 30:
        return False

    # Reject placeholders and incomplete greetings
    if re.search(r"\[[^\]]*\]", reply):
        return False

    if re.search(r"(?im)^\s*Dear\s*,?\s*$", reply):
        return False

    # if re.search(r"\bAB-\d{4,}\b", reply):
    #     return False

    # Reject explicit unsupported commitments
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


def generate_reply(customer_message):
    if not customer_message or not customer_message.strip():
        raise ValueError("Customer message cannot be empty.")

    prompt = f"""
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
If necessary, keep the reply concise rather than leaving an incomplete sentence.

Return only the reply.
"""

    for attempt in range(3):
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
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

        reply = response.json().get("response", "").strip()

        reply = re.sub(
            r"\[(?:Customer Name|Customer|Name|Order Number)\]",
            "",
            reply,
            flags=re.IGNORECASE
        ).strip()

        if validate_reply(reply):
            return reply

        print(f"Attempt {attempt + 1}: Reply failed validation. Retrying...")

    raise ValueError(
        "Could not generate an acceptable reply after 3 attempts."
    )