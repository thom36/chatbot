class PromptGenerator:

  def __init__(self):
    pass

#   def get_prompt(self):
#     prompt = f"""This is your knowledge base :
# {self.context}

# Question : {self.query}

# Answer clearly, concisely and precisely using only these extracts."""
#     return prompt

  def get_prompt(self, query, context):
    prompt = f"""You are an assistant in sustainable finance.
    Your task is to answer some questions related to this subject. This is your knowledge base :
    {context}

    This is the question : {query}

    Answer clearly, concisely and precisely using only these extracts.
    """
    return prompt