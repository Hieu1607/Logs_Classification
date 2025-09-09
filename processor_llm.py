import re

from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # take environment variables from .env file
client = Groq()


def classify_with_llm(log_message):
    prompt = f"""Classify the following log message into one of these categories:(1) Workflow, (2) Deprecation Warning.
    If you can't figure out a category, return "Unclassified".
    Only return the category name, nothing else.
    Log message: {log_message}"""
    completion = client.chat.completions.create(
        model="deepseek-r1-distill-llama-70b",
        messages=[{"role": "user", "content": prompt}],
    )

    # Remove <think> tags and their content
    response = completion.choices[0].message.content
    cleaned_response = re.sub(
        r"<think>.*?</think>", "", response, flags=re.DOTALL
    ).strip()
    return cleaned_response


if __name__ == "__main__":
    test_log = "2023-10-01 12:00:00 - WARNING - This feature is deprecated and will be removed in future versions."
    category = classify_with_llm(test_log)
    print(f"Log Message: {test_log}\nCategory: {category}")
