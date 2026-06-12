from groq import Groq

client = Groq(api_key="config.GROQ_API_KEY")

while True:
    print("\n1. Sentence")
    print("2. Paragraph")
    print("3. Story")
    print("4. Poem")
    print("5. Exit")

    choice = input("Enter your choice: ")

    prompts = {
        "1": "Generate one interesting sentence.",
        "2": "Generate a short paragraph.",
        "3": "Generate a short story for students.",
        "4": "Generate a short poem.",
    }

    if choice == "5":
        print("Goodbye!")
        break

    if choice not in prompts:
        print("Invalid choice!")
        continue

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompts[choice]}
        ]
    )

    print("\nGenerated Text:\n")
    print(response.choices[0].message.content)