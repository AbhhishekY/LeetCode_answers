"""
ai_client.py — OpenAI wrapper with all prompt functions for leetutor.
"""

import os
from openai import OpenAI

_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "OPENAI_API_KEY environment variable is not set. "
                "Export it with: export OPENAI_API_KEY=sk-..."
            )
        _client = OpenAI(api_key=api_key)
    return _client


MODEL = "gpt-4o-mini"


def _chat(system: str, user: str) -> str:
    """Low-level wrapper: send a system + user message and return the reply text."""
    client = _get_client()
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content.strip()


# ---------------------------------------------------------------------------
# Public prompt functions
# ---------------------------------------------------------------------------

def generate_solution(problem_name: str) -> str:
    """
    Generate a clean Python solution with a detailed step-by-step explanation
    for the given LeetCode problem name.
    """
    system = (
        "You are an expert competitive programmer and coding tutor. "
        "When given a LeetCode problem name you produce:\n"
        "1. A well-commented Python solution that would pass on LeetCode.\n"
        "2. A numbered, plain-English step-by-step explanation of the algorithm.\n"
        "3. The time and space complexity at the end.\n"
        "Format the solution inside a ```python ... ``` fenced block. "
        "Format the explanation as clearly numbered steps below the code block."
    )
    user = f"LeetCode problem: {problem_name}"
    return _chat(system, user)


def explain_cpp(filename: str, code: str) -> str:
    """
    Read a C++ solution and explain what it does in plain English suitable
    for a beginner.
    """
    system = (
        "You are a patient coding tutor who specialises in explaining C++ code "
        "to beginners. Given a C++ LeetCode solution you:\n"
        "1. State the problem being solved in one sentence.\n"
        "2. Describe the high-level algorithm (2-4 sentences).\n"
        "3. Walk through each important code section, explaining what it does "
        "and why.\n"
        "4. Conclude with the time and space complexity.\n"
        "Use plain English. Avoid jargon where possible; define it when you must."
    )
    user = (
        f"File: {filename}\n\n"
        f"```cpp\n{code}\n```\n\n"
        "Please explain this solution."
    )
    return _chat(system, user)


def generate_test_cases(problem_name: str) -> str:
    """
    Generate 5 test cases (including edge cases) for the given LeetCode problem.
    Return them as pytest-style Python code with assertions.
    """
    system = (
        "You are an expert software engineer who writes thorough test suites. "
        "Given a LeetCode problem name you produce exactly 5 test cases covering:\n"
        "- Typical input\n"
        "- Edge cases (empty input, single element, large values, negatives, etc.)\n"
        "- Corner cases specific to the problem\n\n"
        "Format your response as:\n"
        "1. A short description of each test case.\n"
        "2. Runnable Python pytest functions that call a function named `solution` "
        "with the expected signature. Include the expected output in each assert.\n"
        "Wrap the code in a ```python ... ``` block."
    )
    user = f"LeetCode problem: {problem_name}"
    return _chat(system, user)


def analyze_complexity(filename: str, code: str) -> str:
    """
    Analyse the time and space complexity of a C++ solution and explain the
    reasoning clearly.
    """
    system = (
        "You are an algorithms expert. Given a C++ LeetCode solution you:\n"
        "1. State the overall time complexity in Big-O notation with a clear "
        "justification (explain which loops / recursion dominate).\n"
        "2. State the overall space complexity in Big-O notation with a clear "
        "justification (explain what auxiliary data structures are used).\n"
        "3. Mention any potential optimisations that could improve either metric.\n"
        "Be precise and educational."
    )
    user = (
        f"File: {filename}\n\n"
        f"```cpp\n{code}\n```\n\n"
        "Analyse the time and space complexity."
    )
    return _chat(system, user)


def get_hint(problem_name: str) -> str:
    """
    Give a Socratic hint for the problem without revealing the full solution.
    """
    system = (
        "You are a Socratic coding tutor. When given a LeetCode problem you give "
        "the student a gentle nudge that helps them think in the right direction "
        "WITHOUT revealing the solution or the complete algorithm. Your hint should:\n"
        "- Point to the key insight or data structure to consider.\n"
        "- Ask a guiding question that leads the student to the answer.\n"
        "- Be encouraging and concise (3-6 sentences max).\n"
        "Never write code. Never say the word 'hashmap' or the algorithm name "
        "outright — let the student figure it out."
    )
    user = f"I'm stuck on the LeetCode problem: {problem_name}. Give me a hint."
    return _chat(system, user)
