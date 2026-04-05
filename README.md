Agentic AI Lab

Overview
This repository contains implementations of AI agents as part of the Software Lab on Agentic AI Systems.
The objective is to understand how agents take input, make decisions, use tools, and perform multi-step reasoning.

Folder Structure

agentic-ai-lab
│
├── day1 → Rule-Based Agent
├── day2 → Tool-Based Agent
├── day3 → LLM-Based Agent (Ollama + Simulated)
├── day4 → Multi-Step Planning Agent
│
└── README.md

Concepts Covered

Agent Architecture (Input → Decision → Action)
Rule-based reasoning
Tool abstraction
LLM-based decision making
Offline LLM using Ollama
Multi-step planning and execution

How to Run

Run from project root:

python day1/agent.py
python day2/agent.py
python day3/agent_ollama.py
python day4/agent_ollama.py

Day 1: Rule-Based Agent

Objective
Build a simple agent using rule-based logic.

Features

Greeting
Date retrieval
Calculator
Unknown input handling

Learning Outcome

Basic agent pipeline
Rule-based decision making

Day 2: Tool-Based Agent

Objective
Extend the agent to use external tools.

Tools Implemented

Calculator
Weather (mock data)
Summarizer
Word count

Features

Modular design using tools.py
Tool selection logic
Quoted text handling

Learning Outcome

Tool abstraction
Modular programming

Day 3: LLM-Based Agent (Ollama)

Objective
Use an LLM for intelligent decision making.

Approach

Local LLM using Ollama (phi3 model)
Strict prompting for tool selection
Fallback logic for correctness

Features

Natural language understanding
Tool selection using LLM
Word count from quoted text
LLM-based summarization

Learning Outcome

LLM integration
Prompt engineering
Hybrid AI systems

Day 4: Multi-Step Planning Agent

Objective
Build an agent that solves multi-step tasks.

Approach

Task planning using keywords
Sequential execution
Intermediate outputs
Combined result summarization

Features

Multi-action queries
Step-by-step execution
Result aggregation
Deterministic summary

Example
Input:
find average of 5,10,15 and summarize

Steps:

Extract numbers
Compute average
Generate summary

Learning Outcome

Task decomposition
Planning-based agents
Sequential reasoning

Notes

OpenAI API was attempted but not used due to quota limitations
Ollama is used for offline LLM execution
Numerical summaries are handled deterministically to avoid hallucinations

Author

Shivanand Doddi