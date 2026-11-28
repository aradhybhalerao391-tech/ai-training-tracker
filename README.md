# AI Training Tracker

A small Python command-line application for recording and reviewing manually entered model-training results.

> **Scope:** This is a Python/OOP and data-persistence learning project. It does not train machine-learning models or calculate metrics from datasets. Accuracy values are entered by the user.

## Features

- Record a model name, epoch count, and reported accuracy.
- List saved training sessions.
- Filter sessions with accuracy of at least 90%.
- Calculate the mean recorded accuracy.
- Find the session with the highest recorded accuracy.
- Persist sessions locally as JSON.
- Validate session fields with a custom exception.

## Requirements

- Python 3.11 or newer
- No third-party Python packages; the application uses the standard library.

## Run locally

```bash
git clone https://github.com/aradhybhalerao391-tech/ai-training-tracker.git
cd ai-training-tracker
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Run the application:

```bash
python main.py
```

The application creates `sessions.json` in the working directory when sessions are saved. This file is local runtime data and is intentionally ignored by Git.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
ai-training-tracker/
├── app/
│   ├── __init__.py
│   ├── analytics.py
│   ├── models.py
│   ├── storage.py
│   └── utils.py
├── tests/
│   └── test_analytics.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Current limitations

- Metrics are manually entered; no ML framework or training pipeline is integrated.
- The success threshold is currently fixed at 90%.
- JSON storage is intended for a single-user local learning project, not concurrent or production use.
- Test coverage is currently limited and should be expanded as the application evolves.

## Learning goals

This project practices Python modules, classes, validation, exceptions, JSON serialization, decorators, generators, and basic unit testing.

## Author

Aradhy Bhalerao — student learning Python, machine learning, and software engineering.
