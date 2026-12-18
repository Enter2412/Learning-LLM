from anthropic import Anthropic
from app.core.settings import setting

api_key=setting.claude_api_key

client=Anthropic(api_key=api_key)
while(True):
    client_input=input("Enter your Prompt :- ")
    response=client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1025,
        messages=client_input
    )
    print(response.text)
    print("write yes for ask // write exist if you want to exist")
    followup_Question = input()
    if followup_Question == "exist":
        print("Thank You use of Sharthi...... Welcome Again When Ever You have Doubt")
        break
    else:
        print ("Next Question :- ")