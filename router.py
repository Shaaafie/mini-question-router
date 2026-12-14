import ollama

MODEL = "llama3.2"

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
    reply = ollama.chat(model=MODEL,
                        messages=[{"role": "user", "content": prompt}])
    return reply["message"]["content"]


def answer(name, question, history=()):
    """Yield the chosen assistant's answer one piece at a time.

    history is the earlier chat, as a list of
    {"role": "user" or "assistant", "content": "..."} messages.
    """
    messages = [{"role": "system", "content": ASSISTANTS[name]},
                *history,
                {"role": "user", "content": question}]
    for piece in ollama.chat(model=MODEL, messages=messages, stream=True):
        yield piece["message"]["content"]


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
        for piece in answer(name, question):
            print(piece, end="", flush=True)
        print()
