import requests
import json 
full_response=""

def generate_answer(query, context, chat_history):
    history_text = ""

    for chat in chat_history[-3:]:
        history_text += f"""
Q: {chat['question']}
A: {chat['answer']}
"""

    prompt = f"""
You are a code assistant.

Previous Conversation:
{history_text}

Context:
{context}

Question:
{query}
"""

    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": True
        }
    )

    

    return res.json()["response"]