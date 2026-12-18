from google import genai
from app.core.settings import setting
api_key=setting.gemini_api_key

def gemini_response(client_input):

    client=genai.Client(api_key=api_key)

    response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=client_input
    )
    return response.text

