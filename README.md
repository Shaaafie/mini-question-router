# Mini Question Router

You type a question. A local AI model decides whether it is a **coding**, **maths** or **study** question, and then an assistant for that subject answers it. A test script measures how often the model picks the right assistant.

## Files

| File | What it does |
| --- | --- |
| `router.py` | Picks an assistant and answers the question |
| `test_router.py` | Scores the router against a list of questions |
| `questions.csv` | 34 test questions with the expected assistant, used while improving the router |
| `holdout.csv` | 10 extra questions that were not looked at while improving |

## How to run it

1. Install [Ollama](https://ollama.com) and download the model:
   ```
   ollama pull llama3.2
   ```
2. Install the Python package:
   ```
   pip install ollama
   ```
3. Ask a question:
   ```
   python router.py
   ```
4. Score the router:
   ```
   python test_router.py
   python test_router.py holdout.csv
   ```

## How it works

Each assistant has a one-line role description. To route a question, the model is shown all three descriptions and asked to reply with one name. If the reply contains none of the three names, the router returns `unsure`. The chosen assistant's description is then put in front of the question to produce the answer.

Some test questions overlap two subjects on purpose, for example "Write a Python function that solves a quadratic equation" (coding, because the person wants code) and "How should I practise for my coding exam next week?" (study, because the person wants revision advice).

## Results

TODO: fill in after running the tests.

| Version | questions.csv | holdout.csv |
| --- | --- | --- |
| First role descriptions | __/34 | not run |
| Improved role descriptions | __/34 | __/10 |

### What I changed

TODO: the wrong answers from the first run, and how the role descriptions were changed because of them.

### What still fails

TODO: questions that are still routed wrongly, and why I think that happens.

### What I'd try next

TODO
