from google import genai
from app.core.settings import setting

api_key=setting.gemini_api_key
client=genai.Client(api_key=api_key)

while(True): 
    client_input= input()
    response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=client_input
    )
    print(response.text)
    print("write yes for ask // write exist if you want to exist")
    followup_Question = input()
    if followup_Question == "exist":
        print("Thank You use of Sharthi...... Welcome Again When Ever You have Doubt")
        break
    else:
        print ("Next Question :- ")