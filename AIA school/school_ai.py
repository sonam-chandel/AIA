# SUPABASE_KEY = "sb_publishable_hYC61hOVUM5reBrjYMi0Ow_ZR9z3dqt"
# api_key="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"


from flask import Flask, render_template, request
from typing import TypedDict
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from datetime import datetime

import gspread
from oauth2client.service_account import ServiceAccountCredentials


app = Flask(__name__)


# -----------------------
# Google Sheets Setup
# -----------------------

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json", scope
)

client = gspread.authorize(creds)

sheet = client.open("AI_Agent_Logs").sheet1


# -----------------------
# Groq AI Model
# -----------------------

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key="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"
)


# -----------------------
# AI Agents
# -----------------------

def greeting_agent(question):

    prompt = f"Welcome the user and respond politely: {question}"

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content


def programming_agent(question):

    prompt = f"You are a programming teacher. Explain simply: {question}"

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content


def grammar_agent(question):

    prompt = f"Correct the grammar of this sentence and explain: {question}"

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content


def research_agent(question):

    prompt = f"Give short research information about: {question}"

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content


def motivation_agent(question):

    prompt = f"Give motivation for students about this topic: {question}"

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content


# -----------------------
# Save to Google Sheet
# -----------------------

def save_to_sheet(question, answer):

    row = [
        str(datetime.now()),
        question,
        answer
    ]

    sheet.append_row(row)


# -----------------------
# Flask Route
# -----------------------

@app.route("/", methods=["GET", "POST"])
def index():

    answer = ""

    if request.method == "POST":

        question = request.form["question"]
        agent = request.form["agent"]

        if agent == "greeting":
            answer = greeting_agent(question)

        elif agent == "programming":
            answer = programming_agent(question)

        elif agent == "grammar":
            answer = grammar_agent(question)

        elif agent == "research":
            answer = research_agent(question)

        elif agent == "motivation":
            answer = motivation_agent(question)

        save_to_sheet(question, answer)

    return render_template("index.html", answer=answer)


# -----------------------
# Run Server
# -----------------------

if __name__ == "__main__":
    app.run(debug=True)