#!/usr/bin/env python3
"""
leetutor.py — AI-powered LeetCode coding tutor CLI.

Commands
--------
  solve      <problem_name>   Generate a Python solution + explanation
  explain    <file.cpp>       Explain an existing C++ solution in plain English
  testcases  <problem_name>   Generate 5 test cases (with edge cases)
  complexity <file.cpp>       Analyse time & space complexity
  hint       <problem_name>   Get a hint without seeing the full solution

Usage examples
--------------
  python leetutor.py solve "Two Sum"
  python leetutor.py explain solutions/Coin\ Change.cpp
  python leetutor.py testcases "Valid Parentheses"
  python leetutor.py complexity solutions/Unique\ Paths.cpp
  python leetutor.py hint "Binary Tree Level Order Traversal"
"""

import argparse
import sys
from pathlib import Path

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule
from rich.text import Text

import ai_client

console = Console()

SOLUTIONS_DIR = Path(__file__).parent / "solutions"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _resolve_cpp_file(raw_path: str) -> Path:
    """
    Accept a path as-is, or search inside solutions/ if the bare filename
    (or the path without leading directory) matches a file there.
    """
    p = Path(raw_path)
    if p.exists():
        return p.resolve()
    # Try inside solutions/
    candidate = SOLUTIONS_DIR / p.name
    if candidate.exists():
        return candidate.resolve()
    # Try treating the whole raw_path as a name inside solutions/
    candidate2 = SOLUTIONS_DIR / raw_path
    if candidate2.exists():
        return candidate2.resolve()
    console.print(
        f"[bold red]Error:[/bold red] File not found: [yellow]{raw_path}[/yellow]\n"
        f"Files in [cyan]solutions/[/cyan]:"
    )
    for f in sorted(SOLUTIONS_DIR.glob("*.cpp")):
        console.print(f"  • {f.name}")
    sys.exit(1)


def _print_header(title: str, subtitle: str = "") -> None:
    console.print()
    console.print(
        Panel(
            Text(title, style="bold cyan", justify="center"),
            subtitle=subtitle,
            border_style="bright_blue",
            expand=False,
            padding=(0, 4),
        )
    )
    console.print()


def _print_ai_output(markdown_text: str) -> None:
    console.print(Markdown(markdown_text))
    console.print()


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------

def cmd_solve(args: argparse.Namespace) -> None:
    problem = args.problem
    _print_header(
        f"Solving: {problem}",
        subtitle="gpt-4o-mini · Python solution + explanation",
    )
    with console.status(
        "[bold green]Generating solution...[/bold green]", spinner="dots"
    ):
        result = ai_client.generate_solution(problem)
    _print_ai_output(result)


def cmd_explain(args: argparse.Namespace) -> None:
    cpp_path = _resolve_cpp_file(args.filename)
    code = cpp_path.read_text(encoding="utf-8")
    _print_header(
        f"Explaining: {cpp_path.name}",
        subtitle="gpt-4o-mini · plain-English walkthrough",
    )
    with console.status(
        "[bold green]Analysing C++ code...[/bold green]", spinner="dots"
    ):
        result = ai_client.explain_cpp(cpp_path.name, code)
    _print_ai_output(result)


def cmd_testcases(args: argparse.Namespace) -> None:
    problem = args.problem
    _print_header(
        f"Test cases: {problem}",
        subtitle="gpt-4o-mini · 5 test cases with edge cases",
    )
    with console.status(
        "[bold green]Generating test cases...[/bold green]", spinner="dots"
    ):
        result = ai_client.generate_test_cases(problem)
    _print_ai_output(result)


def cmd_complexity(args: argparse.Namespace) -> None:
    cpp_path = _resolve_cpp_file(args.filename)
    code = cpp_path.read_text(encoding="utf-8")
    _print_header(
        f"Complexity analysis: {cpp_path.name}",
        subtitle="gpt-4o-mini · Big-O time & space",
    )
    with console.status(
        "[bold green]Analysing complexity...[/bold green]", spinner="dots"
    ):
        result = ai_client.analyze_complexity(cpp_path.name, code)
    _print_ai_output(result)


def cmd_hint(args: argparse.Namespace) -> None:
    problem = args.problem
    _print_header(
        f"Hint for: {problem}",
        subtitle="gpt-4o-mini · Socratic nudge, no spoilers",
    )
    with console.status(
        "[bold green]Thinking up a hint...[/bold green]", spinner="dots"
    ):
        result = ai_client.get_hint(problem)
    # Hints are short — display in a nice panel
    console.print(
        Panel(
            result,
            title="[bold yellow]Hint[/bold yellow]",
            border_style="yellow",
            padding=(1, 2),
        )
    )
    console.print()


# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="leetutor",
        description=(
            "AI-powered LeetCode tutor. "
            "Requires OPENAI_API_KEY environment variable."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    subparsers = parser.add_subparsers(dest="command", metavar="<command>")
    subparsers.required = True

    # --- solve ---
    p_solve = subparsers.add_parser(
        "solve",
        help="Generate a Python solution with step-by-step explanation",
    )
    p_solve.add_argument("problem", metavar="PROBLEM_NAME", help='e.g. "Two Sum"')
    p_solve.set_defaults(func=cmd_solve)

    # --- explain ---
    p_explain = subparsers.add_parser(
        "explain",
        help="Explain an existing C++ solution file in plain English",
    )
    p_explain.add_argument(
        "filename",
        metavar="FILE",
        help='Path to a .cpp file (or just the filename inside solutions/)',
    )
    p_explain.set_defaults(func=cmd_explain)

    # --- testcases ---
    p_testcases = subparsers.add_parser(
        "testcases",
        help="Generate 5 test cases (edge cases included) for a problem",
    )
    p_testcases.add_argument(
        "problem", metavar="PROBLEM_NAME", help='e.g. "Two Sum"'
    )
    p_testcases.set_defaults(func=cmd_testcases)

    # --- complexity ---
    p_complexity = subparsers.add_parser(
        "complexity",
        help="Analyse time & space complexity of a C++ solution file",
    )
    p_complexity.add_argument(
        "filename",
        metavar="FILE",
        help='Path to a .cpp file (or just the filename inside solutions/)',
    )
    p_complexity.set_defaults(func=cmd_complexity)

    # --- hint ---
    p_hint = subparsers.add_parser(
        "hint",
        help="Get a Socratic hint without seeing the full solution",
    )
    p_hint.add_argument(
        "problem", metavar="PROBLEM_NAME", help='e.g. "Two Sum"'
    )
    p_hint.set_defaults(func=cmd_hint)

    return parser


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        args.func(args)
    except EnvironmentError as exc:
        console.print(f"\n[bold red]Configuration error:[/bold red] {exc}\n")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[dim]Cancelled.[/dim]")
        sys.exit(0)
    except Exception as exc:  # noqa: BLE001
        console.print(f"\n[bold red]Unexpected error:[/bold red] {exc}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
