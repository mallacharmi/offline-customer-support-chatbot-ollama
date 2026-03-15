# Project Setup Guide

This document explains how to install dependencies and run the Offline Customer Support Chatbot.

---

## 1. Install Ollama

Download Ollama from the official website:

https://ollama.com

Install the application according to your operating system.

Verify installation:

```
ollama --version
```

---

## 2. Download the Llama 3.2 Model

Run the following command:

```
ollama pull llama3.2:3b
```

This downloads the 3B parameter version of the model.

---

## 3. Test the Model

You can test if the model works by running:

```
ollama run llama3.2:3b
```

Type a message to confirm the model responds.

Exit with:

```
/bye
```

---

## 4. Install Python Dependencies

Install required libraries:

```
pip install requests datasets
```

---

## 5. Run the Chatbot

Navigate to the project folder and run:

```
python chatbot.py
```

The script will:

- Send queries to the Ollama model
- Generate responses
- Save results for evaluation

---

## 6. Output Location

Generated responses will be stored in:

```
eval/results.md
```

This file also includes manual evaluation scores.

---

## System Requirements

- Python 3.8+
- Ollama installed
- Internet connection (only for model download)
- Minimum 8GB RAM recommended
