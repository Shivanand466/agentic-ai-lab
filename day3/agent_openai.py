from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

def decide_tool(user_input):
    prompt = f"""
    You are an AI agent.
    Decide which tool to use from:
    calculator, weather, summarize, word_count

    Input: {user_input}

    Only output the tool name.
    """

    response = llm.invoke(prompt)
    return response.content.strip().lower()

def run_agent():
    while True:
        user_input = input("You: ")

        if user_input == "exit":
            break

        tool = decide_tool(user_input)
        print("LLM Decision:", tool)

run_agent()