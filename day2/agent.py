from tools import calculator, weather, summarize, word_count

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

def run_agent():
    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            break

        tool = decide_tool(user_input)

        if tool == "calculator":
            expression = user_input.replace("calculate", "")
            print("Agent:", calculator(expression))

        elif tool == "weather":
            words = user_input.split()
            city = words[-1] if len(words) > 1 else "nagpur"
            print("Agent:", weather(city))

        elif tool == "summarize":
            text = user_input.replace("summarize", "").strip()
            print("Agent:", summarize(text))

        elif tool == "word_count":
            text = user_input.replace("count", "").strip()
            print("Agent:", word_count(text))

        else:
            print("Agent: I don't understand")

run_agent()