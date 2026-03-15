# Offline Customer Support Chatbot with Ollama and Llama 3.2

## Project Overview

This project implements an **offline customer support chatbot** for a fictional e-commerce store called **Chic Boutique**.
The chatbot runs completely on a local machine using **Ollama** and the **Llama 3.2 (3B)** language model.

The system demonstrates how businesses can use **local Large Language Models (LLMs)** to provide automated customer support while ensuring **data privacy and eliminating API costs**.

The chatbot answers common customer queries such as:

- Order tracking
- Discount code issues
- Shipping questions
- Returns and refunds
- Account problems

All responses are generated locally without sending any data to external servers.

---

## Technologies Used

- Python
- Ollama
- Llama 3.2 (3B)
- Requests Library
- Markdown

---

## Key Features

- Fully **offline AI chatbot**
- Uses **local LLM inference**
- Implements **Zero-shot prompting**
- Implements **One-shot prompting**
- Logs responses for evaluation
- Manual evaluation of model performance

---

## Project Structure

```
offline-chatbot
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval
    └── results.md
```

---

## Prompting Techniques Used

### Zero-Shot Prompting

The model is given instructions and a customer query without any example responses.

### One-Shot Prompting

The model is provided with one example query and response before answering the actual query.

This helps guide the model toward generating better structured responses.

---

## Evaluation

The chatbot responses were evaluated using the following criteria:

- **Relevance** – How well the response answers the query
- **Coherence** – Grammar and clarity of the response
- **Helpfulness** – Practical usefulness of the response

Scores range from **1 (Poor) to 5 (Excellent)**.

The results are recorded in:

```
eval/results.md
```

---

## How the System Works

1. Python script loads prompt templates
2. Customer queries are inserted into prompts
3. Requests are sent to Ollama API
4. Llama 3.2 generates responses
5. Results are logged for evaluation

---

## Author

Malla Charmi
BTech Student – Aditya University
