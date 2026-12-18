from openai import OpenAI
from app.core.settings import setting

api_key=setting.chatgpt_api_key
client=OpenAI(api_key=api_key)
def gpt_response(client_input):
    response=client.responses.create(
    model="gpt-4.1-mini",
    input=client_input
    )
    return response.text
   