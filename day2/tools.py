import random

def calculator(expression):
    try:
        expression = expression.replace(" ", "")  # remove all spaces
        return eval(expression)
    except:
        return "Error"

def weather(city="nagpur"):
    weather_data = [
        "Sunny", "Cloudy", "Rainy", "Stormy",
        "Windy", "Foggy", "Hot", "Humid",
        "Drizzle", "Thunderstorms"
    ]
    
    condition = random.choice(weather_data)
    return f"Weather in {city}: {condition}"

def summarize(text):
    return text[:50] + "..." if len(text) > 50 else text

def word_count(text):
    words = text.split()
    return f"Word count: {len(words)}"