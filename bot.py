import ollama

while True:
    question = input("Ask something (or type 'exit' to quit): ")

    if question.lower() in ('exit', 'quit'):
        print("Goodbye!")
        break

    response = ollama.generate(
        model='tinyllama',
        prompt=question
    )

    print("Answer:", response['response'])      