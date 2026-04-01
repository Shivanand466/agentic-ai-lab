\# Agentic AI Lab



\## 📌 Overview



This repository contains implementations of different types of AI agents as part of the Software Lab on Agentic AI Systems.



The goal of this lab is to understand how agents:



\* Take input

\* Make decisions

\* Use tools

\* Perform multi-step reasoning



\---



\## 🗂️ Folder Structure



agentic-ai-lab

│

├── day1  → Rule-Based Agent

├── day2  → Tool-Based Agent

├── day3  → LLM-Based Agent (Simulated)

├── day4  → Multi-Step Planning Agent

│

└── README.md



\---



\## 🧠 Concepts Covered



\* Agent Architecture (Input → Decision → Action)

\* Rule-based reasoning

\* Tool abstraction

\* Simulated LLM decision making

\* Task planning and execution



\---



\## 🚀 How to Run



Run the following commands from the root directory:



python day1/agent.py

python day2/agent.py

python day3/agent.py

python day4/agent.py



\---



\## 🟢 Day 1: Rule-Based AI Agent



\### 🎯 Objective



To build a simple AI agent using rule-based logic.



\### ⚙️ Approach



The agent follows a simple pipeline:

Input → Decision → Action



\* Input is taken from the user

\* Keywords are matched

\* Based on keywords, actions are executed



\### 🧠 Features



\* Greeting response

\* Date retrieval

\* Basic calculator



\### 📌 Learning Outcome



\* Understanding basic agent architecture

\* Rule-based decision making



\---



\## 🟢 Day 2: Tool-Based AI Agent



\### 🎯 Objective



To extend the agent by integrating external tools.



\### ⚙️ Approach



The agent selects and executes tools based on user input.



Tools implemented:



\* Calculator

\* Weather (mock data with random conditions)

\* Summarizer

\* Word Count



\### 🧠 Features



\* Modular design using tools.py

\* Tool selection logic

\* Random weather simulation

\* Default city handling (Nagpur)



\### 📌 Learning Outcome



\* Tool abstraction

\* Modular programming

\* Function-based execution



\---



\## 🟢 Day 3: LLM-Based Agent (Simulated)



\### 🎯 Objective



To simulate an LLM-based decision-making agent.



\### ⚙️ Approach



Instead of rule-based logic, the agent uses a simulated LLM function.



\* The system analyzes user input

\* Decides which tool to use

\* Executes the selected tool



\### 🧠 Features



\* Simulated LLM reasoning

\* Flexible input handling

\* Basic natural language understanding



\### ⚠️ Note



An attempt was made to use OpenAI API, but due to quota limitations, a simulated LLM was implemented to ensure reliability.



\### 📌 Learning Outcome



\* LLM-based decision making

\* Prompt-style reasoning simulation



\---



\## 🟢 Day 4: Multi-Step Planning Agent



\### 🎯 Objective



To build an agent capable of solving multi-step tasks.



\### ⚙️ Approach



The agent performs:



1\. Task planning

2\. Sequential execution



\### 🧠 Features



\* Step-by-step planning

\* Intermediate outputs

\* Supports:



&#x20; \* Average calculation

&#x20; \* Summarization

&#x20; \* Arithmetic expressions



\### 📌 Learning Outcome



\* Task decomposition

\* Sequential reasoning

\* Planning-based agents



\---



\## ⚠️ Notes



\* LLM behavior is simulated in Day 3 to avoid dependency on external APIs.

\* This ensures the system runs reliably without internet or API limits.



\---



\## 👨‍💻 Author



Shivanand Doddi



