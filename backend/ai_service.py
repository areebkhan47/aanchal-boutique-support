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

CUSTOMER MESSAGE:
{customer_message}

Write a customer support reply of 40 to 60 words.

RULES:
Be polite, warm, empathetic and professional.
Acknowledge the customer's specific concern.
Apologize when appropriate.
Ask for the order number if needed.
Explain that our team will review the request.
Never promise or approve a refund, exchange or replacement.
You may use customer details and order references explicitly provided in the message.
Never invent customer names, order numbers or company policies.
Do not use placeholders. Do not include a subject line or signature.
Return only the reply.
Start directly with "Hello!" or "Thank you for contacting us."
Never write "Dear" followed by a blank name.
Do not include email signatures or closing signatures.
Do not claim that an order is already being reviewed.
Do not promise a specific resolution or delivery.
Never suggest that an exchange or replacement will be arranged.
Never state or imply that a refund will be approved or processed.
Never promise delivery, processing times, or a particular outcome.
Only acknowledge the concern and request relevant information.
Do not claim that an action has already been taken.
Reply:
"""

    for attempt in range(3):
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 160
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