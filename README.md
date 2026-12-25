# Gold Analysis Agent

A small agent that answers questions about the gold market in Persian or English. The model decides which tool it needs, reads the result and then writes the answer.

Live demo: https://huggingface.co/spaces/baharkarami/gold-agent

## Screenshots

![Chat with the agent](images/example1.png)

![Market dashboard](images/example2.png)

## What it can do

- Show the gold futures price and a 30 day chart
- Calculate the 20 and 50 day moving averages and the 14 day RSI
- Search this week's news
- Estimate the value of 18k gold in Toman with the free market dollar rate
- Remember the last few messages of the chat

Under each answer the app shows which tools were used.

## How it works

1. You ask a question.
2. The model picks a tool, or answers directly if it doesn't need one.
3. The tool runs and its result goes back to the model.
4. The model writes the final answer.

| Tool | Data source |
|---|---|
| `get_price_history` | Yahoo Finance (`GC=F`) |
| `get_technical_indicators` | calculated from Yahoo Finance prices |
| `search_news` | Tavily |
| `get_gold_value_in_toman` | Yahoo Finance and Navasan |

## Built with

Python, Streamlit, Gemini API (or Ollama), yfinance, Tavily, Navasan and Matplotlib.

## Project files

```
app.py             user interface
gold_agent.py      agent, tools and data
eval_tools.py      checks which tools the model picks
requirements.txt
images/
```

## Run it locally

```bash
git clone https://github.com/baharkarami/gold-analysis-agent.git
cd gold-analysis-agent
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Create a file called `key.env`:

```
GEMINI_API_KEY=your_key
GEMINI_MODEL=gemini-3.5-flash-lite
TAVILY_API_KEY=your_key
NAVASAN_API_KEY=your_key
```

The Navasan key is optional. Without it you can type the dollar rate in the sidebar.

Then start the app:

```bash
streamlit run app.py
```

## Using a local model

You can use Ollama instead of Gemini:

```bash
ollama pull llama3.2:3b
```

Add these lines to `key.env`:

```
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.2:3b
```

In my test this small model wrote poor Persian and read the trend the wrong way, so I use Gemini for real answers.

## Limitations

- Prices are futures prices, not spot.
- The Toman value does not include premium, making charge or tax.
- The dollar rate is updated every 8 hours at most.
- The chat is cleared when the page is refreshed.
- The model can make mistakes. This is not financial advice.

## Author

Bahar Karami