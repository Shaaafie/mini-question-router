import ollama

ASSISTANTS = {
    "coding": "You help with programming questions. Explain simply.",
    "maths": "You solve maths problems, showing each step.",
    "study": "You give advice on revision and time management.",
}


def ask(prompt):
    reply = ollama.chat(model="llama3.2",
                        messages=[{"role": "user", "content": prompt}])
    return reply["message"]["content"]


def route(question):
    roles = "\n".join(f"{name}: {role}" for name, role in ASSISTANTS.items())
    choice = ask(f"{roles}\n\nWhich assistant should answer this? "
                 f"Reply with its name only.\nQuestion: {question}")
    print("Model said:", choice)
    for name in ASSISTANTS:
        if name in choice.lower():
            return name
    return "unsure"


if __name__ == "__main__":
    question = input("Ask a question: ")
    name = route(question)
    print("Sent to:", name)
    if name != "unsure":
        print(ask(f"{ASSISTANTS[name]}\n\nQuestion: {question}"))
