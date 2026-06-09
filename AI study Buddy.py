# Mini AI chatbot
import datetime
import time
name=input("Swagat h, Enter your name:")
presentHour=datetime.datetime.now().hour
if 5<= presentHour<=11:
    print("Good Morning, ",name)
elif 11<= presentHour <=17:
    print("Good afternoon, ",name)
elif 17<= presentHour<=20:
    print("Good Evening, ",name)
else:
    print("Good night, ",name)
print("Hello!👋 I am your Study Buddy🎒🤖")
time.sleep(1)
print("You can talk to me. Type 'bye' anytime to exit.😉")
responses={
    "hi":"Hello 👋",
    "who are you" : "I am your AI Study Buddy",
    "hello":"Hi 🥰",
    "what is pyhton":"Python is a programming Language",
    "motivate me":"Keep going! Every bug you fix makes you a better coder 💪 ",
    "bye":"Goodbye! Keep Learning and keep Smiling 🥰😄"
}
def getResponseofBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return "Abhi I don't know that😔🥲. I am still in my learning mode 📑🔖"
while True:
    userInput=input("Please ask your question:")
    reply=getResponseofBot(userInput)
    print("Bot Response:",reply)
    if "bye"in userInput.lower():
        break