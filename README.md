# 🏅 Gold Analysis AI Agent

An intelligent **bilingual (FA/EN) AI-powered gold market analysis system** built with Streamlit, real-time financial data, news retrieval, and Gemini LLM integration.

This project provides live gold prices, market insights, news analysis, and AI-generated financial summaries in an interactive chat-based UI.

---

##  Live Demo

```
https://huggingface.co/spaces/baharkarami/diabetes-prediction
```

---

##  Application Preview

<p align="center">
  <img src="images/example1.png" width="750"/>
  <img src="images/example2.png" width="750"/>
</p>

---

##  Live Features

*  AI Chat Assistant for gold market questions (Persian & English)
*  Real-time gold price (USD + Toman conversion)
*  Latest financial & macroeconomic news integration
*  Interactive gold price history chart
*  Gemini-powered market analysis (LLM reasoning)
*  Automatic language detection (FA / EN)
*  Live USD → Toman conversion
*  Context-aware financial insights

---

##  System Architecture

The system is composed of three main layers:

### 1. Data Layer

* Yahoo Finance (`yfinance`) → Gold price (GC=F, XAUUSD)
* Exchange rate API → USD to IRR conversion
* Tavily API → Real-time financial news

### 2. Intelligence Layer

* Google Gemini 2.5 Flash
* Prompt engineering for financial reasoning
* Structured bilingual (FA/EN) analysis generation

### 3. Application Layer

* Streamlit UI
* Chat-based interaction system
* Sidebar market dashboard

---

##  Project Structure

```
Gold-Analysis-Agent/
│
├── images/
│   ├── *.png
├── app.py                  # Streamlit frontend UI
├── gold_agent.py          # Core AI + data pipeline
├── requirements.txt       # Dependencies
├── key.env                # API keys (not committed)
└── README.md
```

---

##  Core Modules

###  1. Gold Price Fetching

* Uses Yahoo Finance:

  * `GC=F` (Gold Futures)
  * `XAUUSD=X` (fallback)

###  2. Currency Conversion

* Fetches USD → IRR exchange rate
* Converts to Toman automatically

###  3. News Retrieval

* Tavily Search API
* Queries:

  * inflation
  * interest rates
  * geopolitical events
  * Federal Reserve decisions

###  4. AI Analysis Engine

* Gemini 2.5 Flash model
* Prompt-based structured financial reasoning
* Outputs:

  * Market trend analysis
  * Bullish factors
  * Bearish factors
  * Final disclaimer

---

##  Streamlit Application

### Sidebar Dashboard

*  Live gold price (USD)
*  Price chart (last 30 days)
*  Latest news headlines
*  Chat reset option

### Chat Interface

* User asks questions in FA or EN
* AI responds with:

  * Market analysis
  * Price metrics
  * Currency conversion (Toman)

---

##  Example Output

**User Question:**

>  What is the trend of gold next week?

**AI Response Includes:**

* Market trend interpretation
* Impact of inflation / interest rates
* Dollar strength analysis
* Risk factors
* Final disclaimer: *not financial advice*

---

##  Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/gold-analysis-agent.git
cd gold-analysis-agent
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure API Keys

Create a `key.env` file:

```
GEMINI_API_KEY=your_gemini_key
TAVILY_API_KEY=your_tavily_key
```

---

### 5. Run Application

```bash
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

##  Requirements

```
requests
matplotlib
google-genai
tavily-python
yfinance
python-dotenv
streamlit
```

---

##  AI Prompt Strategy

The system dynamically builds prompts including:

* Current gold price (USD & Toman)
* Latest macroeconomic news
* User question (FA/EN)
* Market context

This allows Gemini to generate **context-aware financial reasoning** instead of generic responses.

---

##  Key Features Summary

* Real-time financial data integration
* AI-driven market interpretation
* Bilingual intelligence (FA/EN)
* Live chart visualization
* News-aware reasoning system
* Lightweight Streamlit deployment

---

##  Disclaimer

This application is for **educational and analytical purposes only**.

It does not provide financial advice.

---

##  Author

**Bahar Karami**

---

## If you like this project

If this project helps you, consider giving it a ⭐ on GitHub.

---

## License

This project is for educational purposes.


