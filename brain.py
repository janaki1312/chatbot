import random
import datetime
from openai import OpenAI

def greet():
    curr_hour = datetime.datetime.now().hour

    if 4 <= curr_hour < 12:
        greeting = "Good Morning!"
    elif 12 <= curr_hour < 17:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"

    response = greeting + " My name is Chip, how can I help you?"
    return response

def calculator(query):
    parts = query.split(" ", 1)
    expression = parts[1]
    result = eval(expression)
    response = "The answer is "+str(result)
    return response

def random_fact():
    with open("facts.txt", "r", encoding="utf-8") as file:
        facts = [line.strip() for line in file]
        response = random.choice(facts)
    return response


def askLLM(query):
    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="9475aa964d123c6cc8fc9c08591f54ddda69a25e5a6bb0e37433fdc92555a0cd"
    )

    output = client.chat.completions.create(model="mistralai/devstral-small-2505:free",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Give answer in short. "+query}
        ])
    response = output.choices[0].message.content
    return response

