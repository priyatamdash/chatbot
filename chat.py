from dotenv import load_dotenv
load_dotenv()

import os
from langchain_mistralai import ChatMistralAI
model = ChatMistralAI(model="mistral-small-2603",temperature=0.9,max_tokens=30)
response = model.invoke("what is cricket")
print(response.content)