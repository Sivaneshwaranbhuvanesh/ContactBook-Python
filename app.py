#mock gpt
import datetime

conversation_history = [{"role":"system","content":"you are helpfull AI"}]

def getai_response(user_input):
    if "time" in user_input.lower():
        return f"the time is {datetime.datetime.now().strftime("%H:%M")}"
    
    if "calculate" in user_input.lower():
        try:
            exp=user_input.split("calculate")[1].strip()
            result = eval(exp)
            return f"the answer is {result}"
        except:
            return f"can not calculate"

    response=f"you asked {user_input}"
    return response

while True:
    user_input=input("you: ").strip()
    if user_input.lower() == "exit":
        print("AI:Goodbye!!")
        break
    conversation_history.append({"role":"user","content":user_input})
    ai_response = getai_response(user_input)

    conversation_history.append({"role":"assistant","content":ai_response})

    print("AI: ",ai_response)
