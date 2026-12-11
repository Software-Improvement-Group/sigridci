# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository. This file only covers the
source code, see [docs/CLAUDE.md](docs/CLAUDE.md) for instructions when working on the documentation.

## Environment setup

- Python 3.9+
- Install test dependencies: `pip3 install --group test` (requires pip 25.1 or newer)

## Commands

- Run unit tests: `python3 -m unittest`
  - Run a single test file: `python3 -m unittest test.test_documentation`
- Run type checks: `python3 -m mypy --disallow-incomplete-defs sigridci`
- Check for syntax newer than Python 3.9, and for unused imports: `python3 -m ruff check sigridci test`

## Portability

Sigrid CI is used across a variety of enterprise environments. Some people use the Docker container, other people
run the code natively. This makes portability the top concern:

- Do not update the required Python version. We need to be very conservative to ensure portability.
  - Python 3.9 support can never be removed, because clients depend on it. This also means the CI pipeline must keep
    testing on Python 3.9.
- Do not depend on any external library in production code. Limit yourself to Python's standard library ONLY. 
- It's OK to depend on libraries in test code.

## Architecture

- Sigrid CI consists of a single Python package that people run from the command line, either via Docker or natively.
- The package is located in the `sigridci/sigridci` directory.
- There are two entry point scripts for using the package:
  - `sigridci.py` is the "normal" entry point for interacting with Sigrid.
  - `sigridci_feedback.py` is a special entry point for on-premise Sigrid.
- The sub-package `sigridci.reports` contains all feedback. Everything that produces output to the user is
  referred to as a "report". Command line output is considered a report, Markdown feedback communicated via a
  GitHub pull request comment is also considered a report.
  - Reports can cover a single capability or combine multiple categories. 
  - For reports that combine multiple capabilities, each "part" of the report that provides input for one of the
    capabilities is called a "fragment".
- The sub-package `sigridci.analysisresults` is for parsing the analysis results received from Sigrid. 

## Code style

- Follow PEP-8, but use camelCase for variable names and function names. PEP-8 makes an exception that this is 
  allowed if it is already the dominant style in the project.
- Do use type hints, but only type hints supported by Python 3.9. So that means you cannot use `str | None`,
  you have to use `Union[str, None]`.
- Prefer double-quoted strings.
