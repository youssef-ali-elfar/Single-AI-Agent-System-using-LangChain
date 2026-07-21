# 🤖 Agentic AI Assistant

A simple AI Agent built with **LangChain** + **OpenRouter**, capable of using tools
(web search and weather lookup) to answer questions. Comes with both a CLI script
and a Streamlit web UI, with streaming responses.

---

## Features

- 🔎 **Web search** via Tavily
- 🌦️ **Live weather data** via Weatherstack
- 🧠 **LLM reasoning** powered by any model available on [OpenRouter](https://openrouter.ai)
- ⚡ **Streaming output** — see the agent's steps (tool calls, observations, final answer) live
- 🖥️ Run from the terminal (`main.py`) or a web UI (`app.py`)

---

## Project Structure

```
.
├── main.py       # Core agent logic: tools, LLM setup, agent, CLI entry point
├── app.py        # Streamlit web interface (imports logic from main.py)
├── .env          # API keys (not committed to git)
└── README.md
```

---

## Requirements

- Python 3.10+
- An [OpenRouter](https://openrouter.ai/keys) API key (required)
- A [Tavily](https://tavily.com) API key (required, free tier available)
- A [Weatherstack](https://weatherstack.com) API key (required, free tier available)

---

## Installation

1. Clone or download the project, then move into the folder:
   ```bash
   cd "Single AI Agent System"
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install streamlit langchain langchain-openai langchain-community python-dotenv certifi requests
   ```

4. Create a `.env` file in the project root with your API keys:
   ```env
   OPEN_ROUTER_KEY=sk-or-v1-your-key-here
   TAVILY_API_KEY=tvly-your-key-here
   WEATHERSTACK_API_KEY=your-key-here
   ```

   ⚠️ **Never commit `.env` to version control or share it publicly.** Add it to `.gitignore`.

---

## Usage

### Run in the terminal
```bash
python main.py
```
Runs a sample query and streams the agent's reasoning steps and final answer to the console.

### Run the web app
```bash
streamlit run app.py
```
Opens a browser tab where you can type a question and watch the agent's response stream in live.

---

## How It Works

1. The user submits a question (e.g. *"What's the capital of India and its current weather?"*).
2. The agent (a **ReAct**-style LangChain agent) decides step by step whether it needs a tool:
   - Uses the **search tool** to look up facts.
   - Uses the **weather tool** to fetch live weather data for a city.
3. Each step (tool call → observation) streams back as it happens.
4. The agent combines everything into a final answer.

---

## Configuration Notes

- The LLM is routed through **OpenRouter** (`base_url="https://openrouter.ai/api/v1"`), so you can swap models by changing the `model` value in `main.py` (e.g. `"openai/gpt-3.5-turbo"`, `"anthropic/claude-3-haiku"`, etc.) — see [openrouter.ai/models](https://openrouter.ai/models) for available options.
- `TAVILY_API_KEY` and `WEATHERSTACK_API_KEY` are required for the respective tools to work. Missing keys will raise a clear error on startup.

---

## Troubleshooting

| Error | Likely Cause |
|---|---|
| `ValidationError: Did not find tavily_api_key` | `.env` missing, misnamed, or not in the same folder as `main.py` |
| `Could not fetch weather data for <city>` | Invalid/missing Weatherstack key, or city name not recognized |
| Agent hangs or times out | Check your internet connection or OpenRouter API status |

---

## License

For personal/educational use.
