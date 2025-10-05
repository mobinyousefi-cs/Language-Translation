# Language Translator (Tkinter + CLI)

A polished Python language translator with a Tkinter GUI and a convenient CLI, powered by `googletrans` and `textblob`.

## Features
- GUI with source/target language dropdowns and auto-detection
- Fast CLI usage: `langtranslator --text "..." --src auto --dest fa`
- Clean `src/` layout, tests, linting (Ruff), formatting (Black), CI
- MIT licensed

## Installation

```bash
git clone https://github.com/mobinyousefi-cs/language-translator.git
cd language-translator
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m textblob.download_corpora  # optional for better detection
