import ollama

ASSISTANTS = {
    "coding": "You help with programming questions: writing code, fixing "
              "errors, and using tools like git or spreadsheet formulas. "
              "Explain simply.",
    "maths": "You solve maths problems, including arithmetic, algebra, "
             "number conversions and counting problems, showing each step.",
    "study": "You give advice on revision, time management and how to "
             "learn or prepare for an exam in any subject, including "
             "coding and maths.",
}


def ask(prompt):
    reply = ollama.chat(model="llama3.2",
                        messages=[{"role": "user", "content": prompt}])
    return reply["message"]["content"]


def route(question):
    roles = "\n".join(f"{name}: {role}" for name, role in ASSISTANTS.items())
    choice = ask(f"{roles}\n\nWhich assistant should answer this? "
                 f"Reply with exactly one word: coding, maths or study.\n"
                 f"Question: {question}")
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
