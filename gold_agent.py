import requests
import matplotlib.pyplot as plt
import yfinance as yf
from google import genai
from google.genai import types
from tavily import TavilyClient
from datetime import datetime

from dotenv import load_dotenv
import os


# API Configuration
load_dotenv("key.env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

tavily = TavilyClient(
    api_key=TAVILY_API_KEY
)


# Language Detection (Bilingual Agent)
def detect_language(text):
    persian_chars = "اآبپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی"

    for char in text:
        if char in persian_chars:
            return "fa"

    return "en"



# Retrieve live gold prices from Yahoo Finance.
def get_gold_price():
    """
    Fetch real-time gold price in USD (ounce).
    """

    ticker = yf.Ticker("GC=F")
    data = ticker.history(period="5d")

    if not data.empty:
        return float(data["Close"].iloc[-1])

    # fallback
    ticker2 = yf.Ticker("XAUUSD=X")
    data2 = ticker2.history(period="5d")

    if not data2.empty:
        return float(data2["Close"].iloc[-1])

    raise ValueError("No gold data available from any source")

# Automatic USD → Toman Rate
def get_usd_toman_rate():
    try:
        url = "https://api.exchangerate.host/latest?base=USD&symbols=IRR"

        res = requests.get(url, timeout=30)
        data = res.json()

        irr = data["rates"]["IRR"]

        toman = irr / 10  # convert Rial → Toman

        return round(toman)


    except Exception:
        # fallback value
        return 165000



# Gold Price History
def get_gold_history():

    ticker = yf.Ticker("GC=F")

    history = ticker.history(period="1mo")

    return history


# Plot historical gold prices
def plot_gold_price():
    history = get_gold_history()

    fig, ax = plt.subplots(figsize=(12,5))

    ax.plot(
        history.index,
        history["Close"],
        linewidth=2
    )

    ax.set_title("Gold Price - Last 30 Days")
    ax.set_xlabel("Date")
    ax.set_ylabel("USD")
    ax.grid(True)

    return fig


# Retrieve the latest gold-related news
def get_gold_news():

    try:
        response = tavily.search(
            query="gold price inflation interest rate Federal Reserve dollar geopolitics",
            max_results=5
        )

        return response.get("results", [])

    except Exception as e:
        print("News Error:", e)
        return []

    except Exception as e:

        print("News Error:",e)

        return []



# News Summary (Pre-LLM Compression)
def summarize_news(news):

    summary = ""

    for item in news:

        title = item.get("title", "")

        summary += "- " + title + "\n"

    return summary


# Create a structured prompt for Gemini
def build_prompt(language, question, price, toman, news):

    if language == "fa":

        prompt = f"""
تو یک تحلیل‌گر حرفه‌ای بازار طلا هستی.

سوال کاربر:
{question}

قیمت طلا:
{price:.2f} دلار
{toman:,} تومان

اخبار:
{news}

وظیفه:
- تحلیل بازار
- پاسخ ساده و دقیق
- بررسی اخبار
- ذکر عوامل صعودی و نزولی

در پایان بنویس: این تحلیل توصیه مالی نیست.
"""

    else:

        prompt = f"""
You are a professional gold market analyst.

User Question:
{question}

Gold Price:
{price:.2f} USD
{toman:,} Toman


News:
{news}

Task:
- Analyze market
- Answer clearly
- Provide bullish & bearish factors

End with disclaimer: not financial advice.
"""

    return prompt


# Gold Analysis Agent (Combine all modules into one AI agent)
def gold_agent(question):

    # Detect language
    lang = detect_language(question)

    # Get market data
    price = get_gold_price()
    usd_toman = get_usd_toman_rate()

    toman_price = price * usd_toman

    # Get news
    news = get_gold_news()
    news_text = summarize_news(news)

    # Build prompt
    prompt = build_prompt(
        lang,
        question,
        price,
        int(toman_price),
        news_text,
    )

    # Get LLM response
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
    temperature=0.3)
    )

    return {
        "answer": response.text,
        "price": price,
        "toman": int(toman_price),
        "news": news,
    }


# Conversation History(Save user interactions)
chat_history = []
def save_memory(question, answer):

    chat_history.append({
        "q": question,
        "a": answer,
        "time": str(datetime.now())
    })

