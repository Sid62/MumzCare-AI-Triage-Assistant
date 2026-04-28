import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MISTRAL_API_KEY")


def triage_customer_message(message: str):
    url = "https://api.mistral.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Return ONLY valid JSON.

Format:

{{
    "intent": "",
    "urgency": "",
    "sentiment": "",
    "suggested_action": "",
    "escalate": false,
    "confidence": 0.0,
    "suggested_reply": ""
}}

Customer message:
{message}
"""

    payload = {
        "model": "mistral-small",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    result = response.json()

    print("FULL API RESPONSE:", result)

    content = result["choices"][0]["message"]["content"]

    try:
        return json.loads(content)

    except json.JSONDecodeError:
        start = content.find("{")
        end = content.rfind("}") + 1

        if start != -1 and end != -1:
            json_part = content[start:end]
            return json.loads(json_part)

        raise ValueError("Model did not return valid JSON")