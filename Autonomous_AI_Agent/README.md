# Autonomous AI Agent

A Python-based goal-oriented agent that uses an LLM to reason about a user goal, choose tools, inspect tool results, and continue working until it completes the task or reaches a configured step limit.

## Features

- LLM-based reasoning and dynamic tool selection
- Web research through DuckDuckGo
- Safe basic arithmetic calculator
- Markdown/text report generation
- Streamlit user interface
- Visible tool activity log
- Configurable model and execution limit
- API key loaded from an environment file

## Architecture

1. User submits a goal in Streamlit.
2. `agent.py` sends the goal and available tool descriptions to the LLM.
3. The LLM decides whether to answer or call a tool.
4. `tools.py` executes the selected tool.
5. The tool result is returned to the LLM.
6. The LLM can select another tool or produce a final response.
7. The application displays the answer and activity log.

This is an iterative tool-using agent. Its autonomy is bounded by available tools, API access, and a maximum number of rounds.

## Requirements

- Python 3.11+
- An OpenAI API key with API access/billing
- Internet connection for API calls and web search

## Installation

### Windows (PowerShell)

```powershell
# 1. Open this project folder in VS Code or PowerShell
cd path\to\Autonomous_AI_Agent

# 2. Create a virtual environment
py -3.11 -m venv .venv

# 3. Activate it
.venv\Scripts\Activate.ps1

# If PowerShell blocks activation, use:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# .venv\Scripts\Activate.ps1

# 4. Install packages
python -m pip install --upgrade pip
pip install -r requirements.txt

# 5. Create your environment file
Copy-Item .env.example .env
```

Open `.env` and replace `put_your_api_key_here` with your own API key.

### macOS/Linux

```bash
cd Autonomous_AI_Agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your API key.

## Run the project

```bash
streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`. Open it in your browser, enter a goal, and click **Run autonomous agent**.

## Example goals to test

- Research recent trends in data analytics and write a report with source links.
- Find explanations of supervised and unsupervised learning and compare them.
- Calculate the percentage increase from 450 to 575 and explain the result.
- Research three Python data visualization libraries and save a comparison report.

The web search tool can return no results or fail if the search provider is unavailable. The agent should report this limitation rather than inventing sources.

## Project structure

```text
Autonomous_AI_Agent/
├── app.py
├── agent.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── outputs/
```

## Security notes

- Never upload `.env` or expose your API key.
- Do not add tools that send emails, make purchases, delete files, or modify external accounts without explicit user confirmation.
- The included calculator uses a restricted arithmetic parser, not unrestricted `eval`.
- Web search results are untrusted content. Verify important facts using reliable sources.
- The agent is limited to the tools implemented in `tools.py` and the configured maximum number of rounds.

## Troubleshooting

**Missing API key:** Confirm `.env` exists in the project root and contains `OPENAI_API_KEY=...`. Restart Streamlit after changing it.

**Model access error:** Set `OPENAI_MODEL` in `.env` to a model available to your API account.

**Module not found:** Activate the virtual environment and run `pip install -r requirements.txt`.

**Web search error:** Check the internet connection and reinstall dependencies with `pip install -r requirements.txt`.

## GitHub submission

1. Create a new empty repository on GitHub named `Autonomous-AI-Agent`.
2. Make sure `.env` is not included.
3. From the project folder run:

```bash
git init
git add .
git commit -m "Build autonomous AI agent"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Autonomous-AI-Agent.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Limitations

This is a practical starter implementation, not an unrestricted autonomous system. It does not browse arbitrary pages deeply, run shell commands, or take external actions. Its reasoning quality depends on the selected model and its results depend on tool availability.
