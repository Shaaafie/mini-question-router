# Mini Question Router

You type a question. A local AI model decides whether it is a **coding**, **maths** or **study** question, and then an assistant for that subject answers it. A test script measures how often the model picks the right assistant.

## Files

| File | What it does |
| --- | --- |
| `router.py` | Picks an assistant and answers the question |
| `app.py` | A chat page in the browser that uses the router |
| `test_router.py` | Scores the router against a list of questions |
| `questions.csv` | 34 test questions with the expected assistant, used while improving the router |
| `holdout.csv` | 10 extra questions that were not looked at while improving |
| `requirements.txt` | The Python packages the project needs |

## How to run it

1. Install [Ollama](https://ollama.com) and download the model:
   ```
   ollama pull llama3.2
   ```
2. Install the Python packages:
   ```
   pip install -r requirements.txt
   ```
3. Open the chat page in your browser:
   ```
   streamlit run app.py
   ```
   Or ask one question in the terminal:
   ```
   python router.py
   ```
4. Score the router:
   ```
   python test_router.py
   python test_router.py holdout.csv
   ```

## How it works

Each assistant has a short role description. To route a question, the model is shown all three descriptions and asked to reply with exactly one word: coding, maths or study. If the reply contains none of those words, the router returns `unsure`. The chosen assistant's description is then put in front of the question to produce the answer.

The chat page shows which assistant answered each question. Answers appear word by word as the model writes them, and the assistant is given the earlier messages, so follow-up questions work. The sidebar can skip the router and send a question straight to one assistant, which is useful when the router picks wrongly.

Some test questions overlap two subjects on purpose, for example "Write a Python function that solves a quadratic equation" (coding, because the person wants code) and "How should I practise for my coding exam next week?" (study, because the person wants revision advice).

## Results

| Version | questions.csv | holdout.csv |
| --- | --- | --- |
| First version | 18/34 (53%) | not run |
| Improved version | 31/34 (91%) | 8/10 (80%) |

By subject:

| Subject | First version | Improved version | Holdout |
| --- | --- | --- | --- |
| coding | 1/12 | 12/12 | 3/3 |
| maths | 8/11 | 10/11 | 2/4 |
| study | 9/11 | 9/11 | 3/3 |

These scores measure the routing step only, not how good the answers are. Each score comes from a single run. The model does not always give the same reply to the same question, so a score could move by a question or two on another run.

### What went wrong in the first version

15 of the 16 wrong answers were `unsure`. The model usually knew the subject, but it invented its own label instead of using one of mine. The prompt said "Reply with its name only", and the model replied with things like "Python Assistant", "Git", "Excel", "Code." and "Permutation". My code looks for the exact words `coding`, `maths` or `study`, so all of these counted as wrong. Coding was hit hardest, with 1 out of 12 correct.

Only one question was sent to the wrong assistant: "How should I practise for my coding exam next week?" went to coding instead of study.

### What I changed

1. The routing prompt now lists the allowed answers: "Reply with exactly one word: coding, maths or study."
2. The role descriptions now say which kinds of question each assistant takes. For example, the study description says it covers preparing for an exam "in any subject, including coding and maths".

After the change the model never invented a label again. Every reply in both test runs was one of the three words.

### What still fails

The model sends too many questions to coding. All five remaining mistakes went there.

Three are overlap questions from the main set, where the model followed a topic word instead of what the person wanted:

- "What is the best way to learn Python in a month?" (expected study)
- "How should I practise for my coding exam next week?" (expected study)
- "How many ways can I arrange the letters in the word CODE?" (expected maths)

Two are plain maths questions from the holdout set, with no coding word in them at all:

- "Solve 2x - 7 = 11" (expected maths)
- "What is the average of the numbers 3 and 9 and 12?" (expected maths)

The holdout result matters most. The main set shows 91%, but I wrote the new descriptions while looking at that set's wrong answers. On questions I had not looked at, the score was 80%, and it showed a kind of mistake the main set did not: ordinary maths being sent to coding. I don't know the cause yet. Coding is listed first in the prompt and I made its description longer, and either could be pulling questions towards it.

### What I'd try next

- **Change the order of the assistants** in the prompt and rerun the tests, to see whether coding wins because it is listed first.
- **Add a few example questions with the right answer** to the prompt, including one overlap example such as a revision question about a coding exam.
- **Run each test several times** and report the average, so that one lucky or unlucky run doesn't decide the score.
- **Write a bigger holdout set.** Ten questions is small: one question changes the score by 10 percentage points.
- **Try a larger model** with the same prompt and questions, to see how much of the problem is the model and how much is my prompt.
