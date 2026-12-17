
"""
*Name:Rohan
*Due Date:
*Program Name:Botero Survival Guide Chatbot
*Extra:Uses OpenRouter AI
"""
import os
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.dirname(script_dir)

load_dotenv(os.path.join(script_dir, ".env"))
from dotenv import find_dotenv
print("env file found at:", find_dotenv())

url="https://openrouter.ai/api/v1/chat/completions"
model="openrouter/free"
apikey=os.getenv("OPENROUTER_API_KEY")

# Load the prompt from a separate file
with open(os.path.join(script_dir, "prompt.txt"), "r", encoding="utf-8") as file:
    system_prompt = file.read()

app=Flask(
    __name__,
    template_folder=os.path.join(project_dir, "templates"),
    static_folder=os.path.join(project_dir, "static"),
)

# The list that stores every line of the chat
chat=[]

# Function A: gives the help message
def helpmessage():
    return "Commands you can type: /help shows this message, /clear erases the chat"

# Function B: erases the whole chat
def clearchat():
    chat.clear()

# Sends the chat to the AI and returns its answer
def askai(lines):
    if apikey==None:
        return "No api key found. Check your .env file."

    conversation=""
    for line in lines:
        conversation=conversation+line+"\n"

    prompt=system_prompt+"\nHere is the chat so far:\n"+conversation

    headers={"Authorization":"Bearer "+apikey}
    data={"model":model,"messages":[{"role":"user","content":prompt}]}
    response=requests.post(url,headers=headers,json=data)

    if response.status_code==200:
        answer=response.json()["choices"][0]["message"]["content"]
        return answer
    else:
        return "Sorry the AI could not answer. Check your api key."

# Runs when the page opens or when the user presses Send
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        usertext=request.form.get("message").strip()

        if usertext=="/help":
            chat.append("You: "+usertext)
            chat.append("Bot: "+helpmessage())

        elif usertext=="/clear":
            clearchat()

        elif usertext!="":
            chat.append("You: "+usertext)
            chat.append("Bot: "+askai(chat))

    return render_template("index.html",messages=chat)
app.run(debug=True)
