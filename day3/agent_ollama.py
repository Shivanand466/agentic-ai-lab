import sys
import os
import re
import ollama

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from day2.tools import calculator, weather


# -------------------------------
# Helper Functions
# -------------------------------

def extract_expression(text):
    return "".join(re.findall(r"[0-9+\-*/().]", text))


def extract_quoted_text(text):
    match = re.search(r'"(.*?)"', text)
    return match.group(1) if match else None


def word_count(text):
    return len(text.split())


def summarize_with_llm(text):
    prompt = f"""
Summarize the following text in a concise and meaningful way.
Keep it short.

Text:
{text}

Summary:
"""

    response = ollama.chat(
        model='phi3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content'].strip()


# -------------------------------
# LLM Decision (STRICT)
# -------------------------------

def llm_decide_tool(user_input):
    prompt = f"""
You are a strict AI classifier.

Choose ONLY ONE tool from this list:
calculator
weather
summarize
word_count

Rules:
- Output ONLY one word
- No explanation

Input: {user_input}
Answer:
"""

    response = ollama.chat(
        model='phi3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content'].strip().lower()


# -------------------------------
# MAIN AGENT
# -------------------------------

def run_agent():
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        # Step 1: LLM decision
        raw_tool = llm_decide_tool(user_input)
        tool = raw_tool.split()[0]

        # Step 2: Fallback corrections (VERY IMPORTANT)
        lower_input = user_input.lower()

        if "count" in lower_input:
            tool = "word_count"
        elif any(op in lower_input for op in ["+", "-", "*", "/"]):
            tool = "calculator"

        print("LLM Decision:", tool)

        # Step 3: Execute tool

        if tool == "calculator":
            expr = extract_expression(user_input)
            print("Agent:", calculator(expr))

        elif tool == "weather":
            words = user_input.split()
            city = words[-1] if len(words) > 1 else "nagpur"
            print("Agent:", weather(city))

        elif tool == "word_count":
            quoted = extract_quoted_text(user_input)
            text = quoted if quoted else user_input
            print("Agent:", word_count(text))

        elif tool == "summarize":
            quoted = extract_quoted_text(user_input)
            text = quoted if quoted else user_input
            print("Agent:", summarize_with_llm(text))

        else:
            print("Agent: I don't understand")


# -------------------------------
# RUN
# -------------------------------

if __name__ == "__main__":
    run_agent()