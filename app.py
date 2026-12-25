from datetime import datetime
from zoneinfo import ZoneInfo

import matplotlib.pyplot as plt
import streamlit as st

from gold_agent import (
    get_gold_news,
    get_gold_price,
    get_usd_rate,
    gold_agent,
    gram_18k_toman,
    plot_gold_price,
)

st.set_page_config(page_title="Gold Analysis Agent", page_icon="🏅", layout="wide")

# Each paragraph picks RTL or LTR from its own first letter
st.markdown(
    """<style>
    [data-testid="stChatMessage"] :is(p, li, h1, h2, h3, h4) {
        unicode-bidi: plaintext; text-align: start;
    }
    </style>""",
    unsafe_allow_html=True,
)

st.title("🏅 Gold Analysis AI Agent")


@st.cache_data(ttl=300)
def cached_price():
    return get_gold_price()


@st.cache_data(ttl=900)
def cached_news():
    return get_gold_news()


st.session_state.setdefault("messages", [])

with st.sidebar:
    st.header("📊 Market Dashboard")
    auto_rate, rate_time = get_usd_rate()
    manual_rate = st.number_input(
        "نرخ دستی دلار (تومان)",
        min_value=0,
        value=0,
        step=1000,
        help="0 = use the automatic rate",
    )
    usd_toman = manual_rate or auto_rate
    if manual_rate:
        st.caption("نرخ: ورود دستی")
    elif auto_rate:
        updated = datetime.fromtimestamp(rate_time, ZoneInfo("Asia/Tehran"))
        st.metric("دلار بازار آزاد (تومان)", f"{auto_rate:,}")
        st.caption(f"Navasan, {updated:%Y-%m-%d %H:%M} Tehran")
    else:
        st.warning("نرخ خودکار در دسترس نیست؛ دستی وارد کنید.")
    try:
        price = cached_price()
        st.metric("Gold futures (USD/oz)", f"${price:,.2f}")
        if usd_toman:
            st.metric("ارزش ذاتی هر گرم ۱۸ عیار (تومان)", f"{gram_18k_toman(price, usd_toman):,}")
    except Exception as e:
        st.error(f"Price unavailable: {e}")

    st.divider()
    if st.button("📈 Show Chart"):
        try:
            fig = plot_gold_price()
            st.pyplot(fig)
            plt.close(fig)
        except Exception as e:
            st.error(f"Chart unavailable: {e}")

    st.divider()
    if st.button("📰 Latest News"):
        news = cached_news()
        if not news:
            st.warning("No news available")
        for item in news:
            st.markdown(f"📰 [{item.get('title', 'No title')}]({item.get('url', '')})")

    st.divider()
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("tools"):
            st.caption("🔧 " + " | ".join(msg["tools"]))

question = st.chat_input("Ask about gold market... (FA / EN)")

if question:
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Analyzing..."):
                result = gold_agent(question, usd_toman or None, st.session_state.messages)
            st.markdown(result["answer"])
            if result["tools"]:
                st.caption("🔧 " + " | ".join(result["tools"]))
            st.session_state.messages += [
                {"role": "user", "content": question},
                {"role": "assistant", "content": result["answer"], "tools": result["tools"]},
            ]
        except Exception as e:
            print("Agent error:", repr(e))
            code = getattr(e, "code", None)
            hints = {
                429: "سهمیه رایگان تمام شده؛ کمی بعد دوباره امتحان کنید.",
                400: "درخواست یا کلید API نامعتبر است.",
                403: "کلید API اجازه دسترسی ندارد.",
                404: "این مدل در دسترس نیست.",
                503: "سرور مدل شلوغ است؛ دوباره امتحان کنید.",
            }
            detail = str(e) if isinstance(e, RuntimeError) else f"{type(e).__name__} {code or ''}"
            st.error(f"خطا در تحلیل: {hints.get(code, detail)}")
