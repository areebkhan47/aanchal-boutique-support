import requests
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"

def validate_reply(reply):
    words = reply.split()

    # Check minimum length
    if len(words) < 30:
        return False

    # Reject placeholders
    if re.search(r"\[[^\]]*\]", reply):
        return False

    # Reject empty greetings
    if re.search(r"Dear\s*,", reply, re.IGNORECASE):
        return False

    # Reject unsupported policy statements
    unsafe_phrases = [
    "we do not offer refunds",
    "refunds are not available",
    "your exchange is approved",
    "your refund is approved",
    "we guarantee an exchange",
    "steps to exchange your dress",
    "return the dress along with your order number",
    "happy to assist you with a replacement",
    "happy to assist you with exchanging",
    "we will exchange your dress",
    "we will replace your dress",
    "we can provide a replacement",
    "we can exchange your dress"
]

    for phrase in unsafe_phrases:
        if phrase in reply.lower():
            return False

    return True

def generate_reply(customer_message):

    prompt = f"""
You work for Aanchal Boutique customer support.

Customer message:
{customer_message}

Write a friendly and professional reply.

Rules:
- Acknowledge the customer's concern.
- Apologize when appropriate.
- Ask for the order number when relevant.
- Say our team will review the request.
- Do not approve or promise exchanges or refunds.
- Do not invent company policies.
- Do not explain return or shipping procedures.
- Do not use customer names or placeholders.
- Write between 35 and 60 words.
- Return only the customer-facing reply.

Reply:
Hello! Thank you for contacting Aanchal Boutique.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 120
            }
        },
        timeout=120
    )

    response.raise_for_status()

    reply = response.json()["response"].strip()

    # Remove common unwanted placeholder patterns.
    reply = re.sub(
        r"\[(?:Customer Name|Customer|Name|Order Number)\]",
        "",
        reply,
        flags=re.IGNORECASE
    )

    # Validate minimum response length.
    if len(reply.split()) < 30:
        raise ValueError("Generated reply is shorter than 30 words.")

    # Reject remaining bracketed placeholders.
    if re.search(r"\[[^\]]+\]", reply):
        raise ValueError("Generated reply contains a placeholder.")

    if not validate_reply(reply):
        raise ValueError(
            "Generated reply failed safety validation. Please generate again."
    )

    return reply