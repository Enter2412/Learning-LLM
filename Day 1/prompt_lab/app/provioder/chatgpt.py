from openai import OpenAI
from app.core.settings import setting

api_key=setting.chatgpt_api_key
client=OpenAI(api_key=api_key)
while(True):
    client_input=input()
    response=client.responses.create(
    model="gpt-4.1-mini",
    input=client_input
    )
    print(response.text)
    print("write yes for ask // write exist if you want to exist")
    followup_Question = input()
    if followup_Question == "exist":
            print("Thank You use of Sharthi...... Welcome Again When Ever You have Doubt")
            break
    else:
            print ("Next Question :- ")