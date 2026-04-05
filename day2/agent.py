from tools import calculator, weather, summarize, word_count
import re


# -------------------------------
# Helper: Extract quoted text
# -------------------------------

def extract_quoted_text(text):
    match = re.search(r'"(.*?)"', text)
    return match.group(1) if match else None


# -------------------------------
# Decide Tool
# -------------------------------

def decide_tool(user_input):
    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarize"
    elif "count" in user_input:
        return "word_count"
    else:
        return "unknown"


# -------------------------------
# Main Agent
# -------------------------------

def run_agent():
    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            break

        tool = decide_tool(user_input)

        # ---------------- CALCULATOR ----------------
        if tool == "calculator":
            expression = user_input.replace("calculate", "").strip()
            print("Agent:", calculator(expression))

        # ---------------- WEATHER ----------------
        elif tool == "weather":
            words = user_input.split()
            city = words[-1] if len(words) > 1 else "nagpur"
            print("Agent:", weather(city))

        # ---------------- SUMMARIZE ----------------
        elif tool == "summarize":
            quoted = extract_quoted_text(user_input)

            if quoted:
                print("Agent:", summarize(quoted))
            else:
                text = user_input.replace("summarize", "").strip()
                print("Agent:", summarize(text))

        # ---------------- WORD COUNT ----------------
        elif tool == "word_count":
            quoted = extract_quoted_text(user_input)

            if quoted:
                print("Agent:", word_count(quoted))
            else:
                text = user_input.replace("count", "").strip()
                print("Agent:", word_count(text))

        # ---------------- UNKNOWN ----------------
        else:
            print("Agent: I don't understand")


# -------------------------------
# RUN
# -------------------------------

run_agent()