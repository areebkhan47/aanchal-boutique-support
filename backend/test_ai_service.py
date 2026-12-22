from ai_service import generate_reply

test_cases = [
    "My dress is too small. Can I exchange it?",
    "I received a damaged dress and want my money back.",
    "My order has not arrived yet. Please help me."
]

for number, message in enumerate(test_cases, start=1):

    print(f"\n{'=' * 50}")
    print(f"TEST CASE {number}")
    print(f"Customer: {message}")

    try:
        reply = generate_reply(message)

        print("\nGenerated Reply:")
        print(reply)
        print("\nWord Count:", len(reply.split()))

    except Exception as error:
        print("\nError:", error)