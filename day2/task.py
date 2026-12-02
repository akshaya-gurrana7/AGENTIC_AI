
# ============================================================
# DAY 2 - RELOOP AI
# AI-Powered Resource Reuse Platform
# Drive Ready - AI Agents | OPC Initiative
# ============================================================

# Install separately if required:
# pip install groq

import os
import json
from getpass import getpass
from groq import Groq

# 1. GROQ CONNECTION

api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    api_key = getpass("Enter Groq API Key: ")

client = Groq(api_key=api_key)

MODEL = "llama-3.3-70b-versatile"


def ask(question, system_prompt="You are a helpful AI assistant."):
    """Send a question to the Groq AI model and return its response."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# 2. PROMPT ENGINEERING

print("\n========== EXERCISE 1: PROMPT ENGINEERING ==========")

RULES = """
You are ReLoop AI's Resource Assistant.

Rules:
1. Help users reuse unused resources.
2. Suggest donation, resale or exchange.
3. Never invent available resources.
4. Give environmentally friendly suggestions.
5. Be polite and professional.
"""

question = "I have 10 unused notebooks. What can I do?"

print("\nWITHOUT RULES:")
print(ask(question))

print("\nWITH RULES:")
print(ask(question, RULES))


# 3. FEW-SHOT LEARNING - RESOURCE CLASSIFICATION

print("\n========== EXERCISE 2: FEW-SHOT LEARNING ==========")

classifier_prompt = """
You are ReLoop AI's resource classification agent.

Classify resources into:
BOOKS, ELECTRONICS, CLOTHING, FURNITURE, OTHER.

Examples:

Resource: Old engineering textbooks
Category: BOOKS

Resource: Used laptop
Category: ELECTRONICS

Resource: Unused cotton shirts
Category: CLOTHING

Return only the category.
"""

resources = [
    "Old wooden study table",
    "Working second-hand mobile phone",
    "Unused school uniforms",
    "Python programming textbook",
    "Plastic storage containers"
]

for resource in resources:
    result = ask(resource, classifier_prompt)
    print(resource, "->", result)


# 4. JSON EXTRACTION

print("\n========== EXERCISE 3: JSON OUTPUT ==========")

json_prompt = """
You are ReLoop AI's resource information extractor.

Extract:
name, item, quantity, condition, action.

Action must be one of:
DONATE, SELL, EXCHANGE, REUSE, UNKNOWN.

Return only valid JSON.
Use null for missing information.
Quantity must be a number when available.
"""

user_input = """
My name is Akash. I have 5 old engineering books.
They are in good condition and I want to donate them.
"""

json_response = ask(user_input, json_prompt)

print("\nAI JSON RESPONSE:")
print(json_response)

try:
    start = json_response.find("{")
    end = json_response.rfind("}") + 1

    if start == -1 or end == 0:
        raise ValueError("JSON object not found")

    resource_data = json.loads(json_response[start:end])

    print("\nEXTRACTED DETAILS:")
    for key, value in resource_data.items():
        print(key, ":", value)

except (json.JSONDecodeError, ValueError) as error:
    print("JSON processing error:", error)


# 5. CONVERSATION MEMORY

print("\n========== EXERCISE 4: MEMORY ==========")

MAX_TURNS = 2
memory = []

def memory_chat(message):
    """Maintain only the latest two user-assistant exchanges."""

    memory.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are ReLoop AI. Remember the user's details when available."
            }
        ] + memory,
        temperature=0.3
    )

    answer = response.choices[0].message.content

    memory.append({"role": "assistant", "content": answer})

    del memory[:-MAX_TURNS * 2]

    return answer


messages = [
    "My name is Akash.",
    "I have five old books to donate.",
    "I also have an unused laptop.",
    "What is my name?"
]

for msg in messages:
    print("\nUser:", msg)
    print("ReLoop AI:", memory_chat(msg))

print("\nRemaining conversation memory:")
print(memory)


# 6. CUSTOM BUSINESS - RELOOP AI

print("\n========== EXERCISE 5: CUSTOM BUSINESS ==========")

# Resource catalogue

resource_catalogue = {
    "Engineering Books": {
        "category": "BOOKS",
        "condition": "GOOD",
        "action": "DONATE"
    },

    "Old Laptop": {
        "category": "ELECTRONICS",
        "condition": "WORKING",
        "action": "SELL"
    },

    "Unused Clothes": {
        "category": "CLOTHING",
        "condition": "NEW",
        "action": "DONATE"
    },

    "Study Table": {
        "category": "FURNITURE",
        "condition": "GOOD",
        "action": "EXCHANGE"
    }
}


def show_resources():
    """Display the available resources in the ReLoop AI catalogue."""

    for item, details in resource_catalogue.items():
        print(item, ":", details)


RELOOP_SYSTEM = """
You are ReLoop AI, an intelligent resource reuse assistant.

Your mission:
Reduce waste by connecting unused resources with people who need them.

Your responsibilities:
1. Identify unused resources.
2. Suggest donation, resale or exchange.
3. Recommend responsible reuse.
4. Ask for missing resource details.
5. Never claim that a resource is available unless it is in the catalogue.
6. Provide simple and useful recommendations.

Be friendly, helpful and environmentally responsible.
"""

show_resources()

while True:
    user_question = input("\nUser: ")

    if user_question.lower() in ["exit", "quit", "stop"]:
        print("ReLoop AI: Thank you for choosing sustainable reuse!")
        break

    answer = ask(user_question, RELOOP_SYSTEM)
    print("ReLoop AI:", answer)


print("\nDAY-2 COMPLETED SUCCESSFULLY")
