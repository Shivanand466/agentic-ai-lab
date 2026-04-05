import re


# -------------------------------
# Helper Functions
# -------------------------------

def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))


def compute_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0


def compute_expression(text):
    expr = "".join(re.findall(r"[0-9+\-*/().]", text))
    try:
        return eval(expr)
    except:
        return "Error"


def extract_quoted_text(text):
    match = re.search(r'"(.*?)"', text)
    return match.group(1) if match else None


def word_count(text):
    return len(text.split())


def summarize_all(results):
    return "Summary: " + ", ".join(results)


# -------------------------------
# PLANNING
# -------------------------------

def plan_task(user_input):
    user_input = user_input.lower()
    steps = []

    if "average" in user_input:
        steps.extend(["extract_numbers", "compute_average"])

    if any(op in user_input for op in ["+", "-", "*", "/"]):
        steps.append("calculate")

    if "count" in user_input:
        steps.append("count")

    if "summarize" in user_input or "summary" in user_input:
        steps.append("summarize")

    return steps


# -------------------------------
# MAIN AGENT
# -------------------------------

def run_agent():
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        steps = plan_task(user_input)
        print("Plan:", steps)

        step_num = 1
        results = []  # store all outputs
        numbers = None
        current_result = None

        for step in steps:

            if step == "extract_numbers":
                numbers = extract_numbers(user_input)
                print(f"Step {step_num} - Numbers:", numbers)
                step_num += 1

            elif step == "compute_average":
                current_result = compute_average(numbers)
                print(f"Step {step_num} - Average:", current_result)
                results.append(f"average = {current_result}")
                step_num += 1

            elif step == "calculate":
                current_result = compute_expression(user_input)
                print(f"Step {step_num} - Calculation:", current_result)
                results.append(f"calculation = {current_result}")
                step_num += 1

            elif step == "count":
                quoted = extract_quoted_text(user_input)
                text = quoted if quoted else user_input
                current_result = word_count(text)
                print(f"Step {step_num} - Word Count:", current_result)
                results.append(f"word count = {current_result}")
                step_num += 1

            elif step == "summarize":
                summary = summarize_all(results)
                print(f"Step {step_num} - Summary:", summary)
                current_result = summary
                step_num += 1

        print("Final Output:", current_result)


# -------------------------------
# RUN
# -------------------------------

if __name__ == "__main__":
    run_agent()