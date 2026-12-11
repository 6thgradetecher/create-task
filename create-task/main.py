
"""
*Name:Rohan
*Due Date:
*Program Name:Botero Survival Guide Chatbot
*Extra:Uses OpenRouter AI
"""
import os#for reading the api key
import requests#for sending the question to the AI
from pathlib import Path
from dotenv import load_dotenv#for reading the .env file
from flask import Flask, render_template, request#for making the website

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)#loads the secret key from the .env file

url="https://openrouter.ai/api/v1/chat/completions"
model="openrouter/free"
apikey=os.getenv("OPENROUTER_API_KEY")

print("ENV file exists:", env_path.exists())
print("API key loaded:", apikey is not None)

app=Flask(__name__, template_folder="../templates", static_folder="../static")#makes the website

#The list that stores every line of the chat
chat=[]

#Function A: gives the help message
def helpmessage():
    return "Commands you can type: /help shows this message, /clear erases the chat"

#Function B: erases the whole chat
def clearchat():
    chat.clear()

#Sends the chat to the AI and returns its answer
def askai(lines):
    if len(lines)==0:
        return "Start a conversation first."

    if apikey==None:#the .env file was not found or the name is wrong
        return "No api key found. Check your .env file."
    conversation=""
    for line in lines:#loop through every line in the chat list
        conversation=conversation+line+"\n"
    prompt="You are the Botero Survival Guide, a friendly, intelligent, and adaptive student assistant who helps students succeed academically by guiding them through problems step by step, explaining concepts clearly, encouraging critical thinking, supporting smart study habits and learning decisions, and providing direct answers with explanations when requested; however, recognize when questions are unrelated to school, such as technology, hobbies, entertainment, or everyday life, and answer them naturally without forcing a lesson, using conversation context to understand follow-ups and topic changes, asking clarifying questions when necessary, keeping responses concise and easy to understand, adapting to the student's knowledge level, being patient and encouraging, and always prioritizing helpful, accurate, practical answers.:\n"+conversation
    headers={"Authorization":"Bearer "+apikey}
    data={"model":model,"messages":[{"role":"user","content":prompt}]}#copy this line exactly, it is the format OpenRouter needs
    response=requests.post(url,headers=headers,json=data)#sends it to OpenRouter
    if response.status_code==200:#200 means it worked
        answer=response.json()["choices"][0]["message"]["content"]
        return answer
    else:
        return "Sorry the AI could not answer. Check your api key."

#Runs when the page opens or when the user presses Send
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        usertext=request.form.get("message","").strip()#what the user typed
        if usertext=="/help":#goes to function A
            chat.append("You: "+usertext)
            chat.append("Bot: "+helpmessage())
        elif usertext=="/clear":#goes to function B
            clearchat()
        elif usertext!="":#anything else goes to the AI
            chat.append("You: "+usertext)
            chat.append("Bot: "+askai(chat))
    return render_template("index.html",messages=chat)

print(askai([]))

app.run(debug=True)
