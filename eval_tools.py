"""Checks that the agent picks sensible tools. Uses the real APIs: python eval_tools.py"""
from gold_agent import gold_agent

CASES = [
    ("سلام", set()),
    ("قیمت الان طلا چنده؟", {"get_price_history"}),
    ("RSI طلا الان چنده؟", {"get_technical_indicators"}),
    ("What did the Fed do this week?", {"search_news"}),
    ("۵ گرم طلای ۱۸ عیار چقدر می‌ارزه؟", {"get_gold_value_in_toman"}),
]

passed = 0
for question, expected in CASES:
    used = {c.split("(")[0] for c in gold_agent(question, usd_toman=288_000)["tools"]}
    ok = expected <= used if expected else not used
    passed += ok
    print("PASS" if ok else "FAIL", question, sorted(used))
print(f"{passed}/{len(CASES)} passed")
