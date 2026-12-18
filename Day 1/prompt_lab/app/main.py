# test many AI at one Place
from app.provioder.gemini import gemini_response
from app.provioder.chatgpt import gpt_response

print("Hello Everyone Ask Your Question ")
while(True):
    client_input=input("Enter Your Prompt :- ")
    LLM=input("Enter Which LLM You Have To Use Like (Gemini , ChatGPT , Cloude) :- ")
    if LLM == "Gemini":
         print(gemini_response(client_input))
    elif LLM == "ChatGPT":
        print(gpt_response(client_input))
    
    print("write yes for ask // write exist if you want to exist")
    followup_Question = input()
    if followup_Question == "exist":
        print("Thank You use of Sharthi...... Welcome Again When Ever You have Doubt")
        break
    else:
        print ("Next Question :- ")