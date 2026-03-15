import requests
import json

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()

    except Exception as e:
        return f"Error: {e}"


def load_template(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


queries = [
"How do I track my order?",
"My discount code is not working.",
"Can I cancel my order after placing it?",
"How long does shipping take?",
"Do you ship internationally?",
"I received a damaged product. What should I do?",
"How can I return an item?",
"When will my order arrive?",
"Can I change my delivery address?",
"What payment methods do you accept?",
"Why was my payment declined?",
"How do I contact customer support?",
"Can I exchange a product for a different size?",
"Is there a warranty on electronics?",
"Where can I find my order history?",
"How do I apply a promo code?",
"My order status hasn't updated.",
"What if I miss my delivery?",
"Can I order without creating an account?",
"How do I reset my account password?"
]


zero_template = load_template("prompts/zero_shot_template.txt")
one_template = load_template("prompts/one_shot_template.txt")


with open("eval/results.md", "w", encoding="utf-8") as file:

    file.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
    file.write("|---|---|---|---|---|---|---|\n")

    for i, q in enumerate(queries, 1):

        print(f"Processing Query {i}: {q}")

        zero_prompt = zero_template.replace("{query}", q)
        zero_response = query_ollama(zero_prompt)

        one_prompt = one_template.replace("{query}", q)
        one_response = query_ollama(one_prompt)

        file.write(f"| {i} | {q} | Zero-Shot | {zero_response} | | | |\n")
        file.write(f"| {i} | {q} | One-Shot | {one_response} | | | |\n")


print("Finished! Results saved in eval/results.md")