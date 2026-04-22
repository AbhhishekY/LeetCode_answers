# leetutor — AI-powered LeetCode Coding Tutor CLI

A command-line tool that uses **GPT-4o-mini** to help you learn LeetCode problems:
generate solutions, explain existing code, create test cases, analyse complexity,
and get Socratic hints — all from your terminal.

---

## Requirements

- Python 3.10+
- An OpenAI API key

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/AbhhishekY/LeetCode_answers.git
cd LeetCode_answers

# 2. Install dependencies
pip install -r requirements.txt

# 3. Export your OpenAI API key
export OPENAI_API_KEY=sk-...
```

---

## Commands & Examples

### `solve` — Generate a Python solution with explanation

```bash
python leetutor.py solve "Two Sum"
python leetutor.py solve "Longest Substring Without Repeating Characters"
```

Outputs a well-commented Python solution followed by a numbered step-by-step
explanation of the algorithm and its complexity.

---

### `explain` — Explain an existing C++ file in plain English

```bash
python leetutor.py explain "Coin Change.cpp"
python leetutor.py explain solutions/Unique\ Paths.cpp
```

Reads the C++ file from the `solutions/` folder (or any path you give) and
explains what the code does in beginner-friendly language.

---

### `testcases` — Generate 5 test cases (with edge cases)

```bash
python leetutor.py testcases "Two Sum"
python leetutor.py testcases "Valid Parentheses"
```

Returns 5 pytest-style test cases covering typical inputs, edge cases, and
corner cases specific to the problem.

---

### `complexity` — Analyse time & space complexity

```bash
python leetutor.py complexity "Coin Change.cpp"
python leetutor.py complexity solutions/Reorganize\ String.cpp
```

Provides Big-O time and space complexity with a clear justification for each
and suggests potential optimisations.

---

### `hint` — Get a Socratic hint (no spoilers)

```bash
python leetutor.py hint "Two Sum"
python leetutor.py hint "Permutation Sequence"
```

Gives a gentle nudge pointing to the key insight without revealing the
algorithm or writing any code.

---

## Project Structure

```
leetcode/
├── leetutor.py       # CLI entry point (argparse + rich output)
├── ai_client.py      # OpenAI wrapper with all prompt functions
├── requirements.txt  # openai, rich
├── README.md         # this file
└── solutions/        # original C++ LeetCode solutions
    ├── Coin Change.cpp
    ├── Valid Parentheses.cpp
    ├── Unique Paths.cpp
    └── ... (15 more files)
```

---

## Model

All commands use **`gpt-4o-mini`** for a good balance of speed, quality, and cost.
Switch to `gpt-4o` in `ai_client.py` (`MODEL = "gpt-4o"`) for higher-quality output.
