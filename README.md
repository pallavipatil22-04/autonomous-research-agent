# Autonomous Research & Report Generation Agent

An agentic AI pipeline that turns a single research goal into a structured, source-cited Markdown report.

## How it works

```
Goal -> Planner -> Researcher (web search per sub-question) -> Critic -> (loop if gaps) -> Writer -> report.md
```

- **Planner:** breaks the goal into 3 searchable sub-questions.
- **Researcher:** searches the web with Tavily and extracts facts from the results using the LLM.
- **Critic:** checks coverage and, if a major angle is missing, triggers follow-up research (capped at 3 loops).
- **Writer:** compiles all findings into a Markdown report with sources.

## Tech stack

Python, Groq API (GPT-OSS 120B), Tavily Search API

## Setup

1. Clone the repo and create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your own Groq and Tavily API keys.
3. Run the agent:
   ```
   python main.py
   ```
4. Run the evaluation harness (8 test topics):
   ```
   python evaluate.py
   ```

## Evaluation results (8 test topics)

| Metric | Result |
|---|---|
| Average latency | 54.6 s per report |
| Average loops to converge | 1.0 |
| Critic approved | 8/8 |
| Citation validity (URLs that resolve) | 13/15 (87%) |
| Cost per report | $0 (free-tier APIs) |

Citation validity checks that each cited URL returns a successful response. It does not verify that the page supports the claim. The sample size is small.

## Design notes

- The Critic's stopping rule was changed from a vague "is this complete?" check to a coverage-based check, because the original version never approved and always hit the iteration cap.
- The 3-loop cap is a safety bound on cost and latency.

## Limitations

- Sources are only as good as the search results, and some low-quality sites can appear in the source list.
- Report claims are not independently fact-checked.
