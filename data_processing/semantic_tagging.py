# data_processing/semantic_tagging.py
import openai

openai.api_key = 'YOUR_API_KEY'

def semantic_tagging(text):
    response = openai.ChatCompletion.create(
        model='gpt-4',
        messages=[
            {"role": "system", "content": "Tag the following social media post for stock market relevance."},
            {"role": "user", "content": text}
        ],
        max_tokens=50
    )
    return response.choices[0].message['content']