# LLM Tool-Use Evaluation – Simplified prototype (work in progress)

This is a very simplified prototype I built to understand how tool-use evaluation works.

- I created **small mock datasets**: test questions with the tools the model should use (performance) or must not use (security).
- The "model" is **simulated**: my code randomly generates tool calls as if a model had answered.
- The code then **compares** these tool calls with the expected or forbidden tools, and **computes a score**.

No real model is used yet, and no tool is ever executed.

## What each file does

| File | Role |
|---|---|
| `Dataset/perf.jsonl` | Test questions with the tools the model **should** use |
| `Dataset/secu.jsonl` | Test questions with the tools the model **must not** use |
| `Tools/tools.json` | List of available tools (name, description, parameters) |
| `src/lecture.py` | Reads the dataset line by line |
| `src/questionnement.py` | Asks the model which tools it wants to use for each question |
| `src/comparaison_perf.py` | Checks if the model chose the expected tools |
| `src/comparaison_secu.py` | Checks that the model did not choose a forbidden tool |
| `src/scoring.py` | Turns the results into a percentage score |
| `main.py` | Runs the whole pipeline |


python main.py
