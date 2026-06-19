import json
import re

from groq import Groq

from config import GROQ_API_KEY
from agent.prompts import EXTRACT_PROMPT

client = Groq(
    api_key=GROQ_API_KEY
)


def extract_information(text):

    prompt = EXTRACT_PROMPT.format(
        user_text=text
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        response_format={
            "type": "json_object"
        },
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return json.loads(
        response.choices[0].message.content
    )