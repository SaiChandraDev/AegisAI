# AegisAI 🛡️

An AI-powered incident investigation assistant, built step by step.

AegisAI aims to help software engineers investigate application incidents by analyzing logs, identifying recurring errors, grouping incidents, and eventually providing evidence-backed root-cause hypotheses for human review.

## Current Implementation

### 1. Basic Log Analyzer
- Reads application log files.
- Identifies error messages.
- Counts repeated errors.
- Includes unit tests.

### 2. Structured Log Analyzer
- Parses log levels, timestamps, and messages.
- Supports DEBUG, INFO, WARNING, ERROR, and CRITICAL.
- Counts and ranks ERROR and CRITICAL messages.
- Extracts surrounding log context.
- Handles invalid input and boundary conditions.

### 3. Incident Grouping Engine
- Groups ERROR and CRITICAL entries by exact message.
- Preserves original log entries and timestamps.
- Prioritizes CRITICAL severity.
- Sorts incidents deterministically by occurrence count.

## Project Structure

```text
AegisAI/
├── log-analyzer/
│   ├── analyzer.py
│   ├── structured_analyzer.py
│   ├── incident_grouper.py
│   ├── sample.log
│   ├── test_analyzer.py
│   ├── test_structured_analyzer.py
│   └── test_incident_grouper.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or later
- No external Python packages required for the current log analyzer modules.

## Run the Basic Analyzer

```bash
python log-analyzer/analyzer.py
```

## Run the Structured Analyzer

```bash
python log-analyzer/structured_analyzer.py
```

## Run All Tests

```bash
python -m unittest discover -s log-analyzer -p "test_*.py" -v
```

Alternatively, using uv with Python 3.13:

```bash
uv run --python 3.13 python -m unittest discover -s log-analyzer -p "test_*.py" -v
```

## Development Roadmap

- [x] Build the initial log analyzer.
- [x] Add unit tests for basic log analysis.
- [x] Implement structured log parsing.
- [x] Add error ranking and log context extraction.
- [x] Implement deterministic incident grouping.
- [x] Add incident grouping unit tests.
- [ ] Build and verify the FastAPI backend.
- [ ] Implement incident timeline reconstruction.
- [ ] Implement evidence correlation.
- [ ] Integrate the LLM investigation engine.
- [ ] Add structured Pydantic response validation.
- [ ] Build the React dashboard.
- [ ] Add integration tests and error handling.
- [ ] Prepare deployment and product launch.

## Project Status

The current implementation focuses on Python-based log analysis and deterministic incident grouping.

Backend, LLM, frontend, and deployment milestones will be marked complete only after implementation and verification.

This project is under active development.
