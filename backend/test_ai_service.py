from ai_service import generate_reply

customer_message = (
    "My dress is too small. Can I exchange it?"
)

try:
    reply = generate_reply(customer_message)

    print("\nGenerated Customer Reply:\n")
    print(reply)

    print("\nWord Count:", len(reply.split()))

except Exception as error:
    print("\nError:", error)