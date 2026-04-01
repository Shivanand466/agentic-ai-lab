import sys
import os
import re

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from day2.tools import calculator, weather, summarize, word_count


# Simulated LLM decision
def llm_decide_tool(user_input):
    user_input = user_input.lower()

    if any(op in user_input for op in ["+", "-", "*", "/", "add", "subtract", "multiply"]):
        return "calculator"

    elif "weather" in user_input or "temperature" in user_input or "climate" in user_input:
        return "weather"

    elif "summary" in user_input or "summarize" in user_input or "brief" in user_input:
        return "summarize"

    elif "count" in user_input or "words" in user_input or "length" in user_input:
        return "word_count"

    else:
        return "unknown"


def run_agent():
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        tool = llm_decide_tool(user_input)
        print("LLM Decision:", tool)

        if tool == "calculator":
            # Convert words to symbols (optional improvement)
            user_input_mod = user_input.replace("plus", "+").replace("minus", "-")

            # Extract only valid math expression
            expression = "".join(re.findall(r"[0-9+\-*/().]", user_input_mod))

            print("Agent:", calculator(expression))

        elif tool == "weather":
            words = user_input.split()
            city = words[-1] if len(words) > 1 else "nagpur"
            print("Agent:", weather(city))

        elif tool == "summarize":
            print("Agent:", summarize(user_input))

        elif tool == "word_count":
            print("Agent:", word_count(user_input))

        else:
            print("Agent: I don't understand")


if __name__ == "__main__":
    run_agent()