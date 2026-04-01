from datetime import datetime

def handle_input(user_input):
    return user_input.lower()

def decide_action(user_input):
    if "hello" in user_input:
        return "greet"
    elif "date" in user_input:
        return "date"
    elif "calculate" in user_input:
        return "calculate"
    else:
        return "unknown"

def execute_action(action, user_input):
    if action == "greet":
        return "Hello! How can I help you?"
    
    elif action == "date":
        return str(datetime.now())
    
    elif action == "calculate":
        try:
            expression = user_input.replace("calculate", "")
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Error in calculation"
    
    else:
        return "Sorry, I didn't understand."

# Main loop
while True:
    user_input = input("You: ")
    
    if user_input == "exit":
        break
    
    processed = handle_input(user_input)
    action = decide_action(processed)
    result = execute_action(action, processed)
    
    print("Agent:", result)