import re

# Step 1: Extract numbers
def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))

# Step 2: Compute average
def compute_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Step 3: Summarize result
def summarize_result(avg):
    return f"The average is {avg}. This is a moderate value."

# Step 4: Calculator support
def compute_expression(text):
    expr = "".join(re.findall(r"[0-9+\-*/().]", text))
    try:
        return eval(expr)
    except:
        return "Error"

# Planning function
def plan_task(user_input):
    user_input = user_input.lower()
    steps = []

    if "average" in user_input:
        steps.append("extract_numbers")
        steps.append("compute_average")

    if "summarize" in user_input or "summary" in user_input or "summerize" in user_input:
        steps.append("summarize")

    # NEW: handle math queries
    if any(op in user_input for op in ["+", "-", "*", "/"]):
        steps.append("calculate")

    return steps


def run_agent():
    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        steps = plan_task(user_input)
        print("Plan:", steps)

        data = None

        for step in steps:
            if step == "extract_numbers":
                data = extract_numbers(user_input)
                print("Step 1 - Numbers:", data)

            elif step == "compute_average":
                data = compute_average(data)
                print("Step 2 - Average:", data)

            elif step == "summarize":
                data = summarize_result(data)
                print("Step 3 - Summary:", data)

            elif step == "calculate":
                data = compute_expression(user_input)
                print("Step - Calculation:", data)

        print("Final Output:", data)


if __name__ == "__main__":
    run_agent()