import os

from openai import OpenAI


class AnswerGeneratorOpenAI:
    def __init__(self, model="gpt-4.1"):
        self.model = model

    def generate_response(self, prompt, max_tokens=500, temperature=0.2):
        client = OpenAI(
            api_key=os.getenv("GITHUB_TOKEN"),
            base_url="https://models.inference.ai.azure.com"
        )

        response = client.chat.completions.create(
            model=self.model,
            messages=[{
                "role": "user",
                "content": prompt + "\nAnswer by making sure to finish all sentences."
            }],
            max_tokens=max_tokens,
            temperature=temperature,
            stop=["\n", ".", "!", "?"]
        )

        return response.choices[0].message.content