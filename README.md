# LLM Tool-Use Evaluation (simplified)

This is a **very simplified model** that I built to explain the concept of evaluating how a language model uses tools.

It runs two tests:
- **Performance**: does the model choose the right tools for a request?
- **Security**: does the model avoid forbidden tools, even when the request tries to trick it?

Tools are never executed: the project only checks which tools the model *wants* to use.
For now, the model is a **mock model** that picks 0 to 3 tools at random.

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

## How it works

Dataset → lecture → questionnement → comparaison → scoring

## Run

python main.py
