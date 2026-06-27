import streamlit as st

from gold_agent import (
    gold_agent,
    get_gold_price,
    get_gold_news,
    plot_gold_price
)


# ----------------------------- PAGE CONFIG -----------------------------
st.set_page_config(
    page_title="Gold Analysis Agent",
    page_icon="🏅",
    layout="wide"
)

st.title("🏅 Gold Analysis AI Agent")

# ----------------------------- LANGUAGE DETECTION (UI) -----------------------------
def detect_lang(text):
    return "fa" if any("\u0600" <= c <= "\u06FF" for c in text) else "en"


# ----------------------------- TEXT RENDER (RTL / LTR FIX) -----------------------------
def render_text(text, lang):
    direction = "rtl" if lang == "fa" else "ltr"

    return f"""
    <div style="
        direction: {direction};
        text-align: justify;
        font-size: 16px;
        line-height: 1.8;
        padding: 10px;
        border-radius: 10px;
        background-color: #11182710;
    ">
        {text}
    </div>
    """


# ----------------------------- SESSION STATE -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:

    st.header("📊 Market Dashboard")

    try:
        price = get_gold_price()
        st.metric("Gold Price (USD)", f"${price:,.2f}")
    except:
        st.error("Price unavailable")

    st.divider()

    if st.button("📈 Show Chart"):
        st.pyplot(plot_gold_price())

    st.divider()

    if st.button("📰 Latest News"):
        news = get_gold_news()

        if news:
            for item in news:
                st.write("📰", item.get("title", "No title"))
        else:
            st.warning("No news available")

    st.divider()

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# ----------------------------- CHAT HISTORY -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"], unsafe_allow_html=True)


# ----------------------------- USER INPUT -----------------------------
user_input = st.chat_input("Ask about gold market... (FA / EN)")

if user_input:

    lang = detect_lang(user_input)

    # save user msg
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)


    # ----------------------------- AI RESPONSE -----------------------------
    with st.chat_message("assistant"):

        with st.spinner("Analyzing..."):

            try:
                result = gold_agent(user_input)

                answer = result["answer"]

                st.markdown(
                    render_text(answer, lang),
                    unsafe_allow_html=True
                )

                # metrics
                col1, col2 = st.columns(2)

                col1.metric(
                    "Gold Price (USD)",
                    f"${result['price']:,.2f}"
                )

                col2.metric(
                    "Toman",
                    f"{result['toman']:,}"
                )

                # save assistant msg (raw text)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(str(e))