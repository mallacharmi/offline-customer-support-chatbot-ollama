# Evaluation Report: Offline Customer Support Chatbot

## 1. Introduction

Customer support is a critical component of modern e-commerce platforms. Many companies use cloud-based Large Language Models (LLMs) to automate responses to customer queries. However, sending customer data to external APIs can raise privacy and security concerns.

This project explores the feasibility of running a **local AI chatbot** using Ollama and the Llama 3.2 model. The chatbot is designed to handle common e-commerce queries while keeping all data processing on the local machine.

The primary objective of this project is to compare the effectiveness of **Zero-Shot prompting** and **One-Shot prompting** when generating customer support responses.

---

## 2. Methodology

### Dataset Preparation

Customer queries were adapted from the Ubuntu Dialogue Corpus and rewritten to fit an e-commerce context.

Examples include:

- Tracking orders
- Applying discount codes
- Payment issues
- Return requests

A total of **20 customer queries** were used for evaluation.

---

### Prompt Engineering

Two prompt templates were designed:

**Zero-Shot Prompt**
The model receives instructions and the query without examples.

**One-Shot Prompt**
The prompt includes one example query and response before the actual query.

This technique helps guide the model toward generating better responses.

---

### Evaluation Criteria

Responses were manually evaluated using three metrics:

| Metric      | Description                             |
| ----------- | --------------------------------------- |
| Relevance   | How well the response answers the query |
| Coherence   | Clarity and grammatical correctness     |
| Helpfulness | Practical usefulness of the response    |

Each metric was scored on a **1–5 scale**.

---

## 3. Results

The results show that both prompting methods generated generally accurate responses.

However, **One-Shot prompting often produced slightly more structured and concise responses**.

Average observations:

- One-Shot responses were usually **more direct**
- Zero-Shot responses were often **longer and more explanatory**
- Both methods performed well on common customer service queries

The complete evaluation table is available in:

```
eval/results.md
```

---

## 4. Analysis

Some notable observations include:

1. **Zero-Shot responses**
   - More detailed explanations
   - Sometimes slightly verbose
   - Occasionally speculative

2. **One-Shot responses**
   - More concise
   - Better aligned with customer service tone
   - More consistent structure

In several cases, the one-shot prompt improved clarity and response formatting.

---

## 5. Limitations

Although the system works well for general queries, there are some limitations:

- The model cannot access real-time order data
- Responses are generated based on training patterns
- Some answers may include assumptions
- Smaller models like Llama 3.2 (3B) have limited reasoning ability

---

## 6. Conclusion

This project demonstrates that **local LLM deployment is a viable solution for customer support automation**.

Running models locally provides key benefits:

- Strong data privacy
- No API usage cost
- Full control over data processing

The comparison between prompting techniques shows that **One-Shot prompting generally improves response quality and structure**.

Future improvements could include:

- Integrating a product database
- Adding retrieval-based knowledge
- Using larger language models

Overall, this project successfully demonstrates how local AI models can support practical customer service applications.
