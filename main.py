from flask import Flask, render_template, jsonify, request
from langchain_community.llms import Ollama
from langchain_core.messages import HumanMessage
import os
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


app=Flask(__name__)
CORS(app)
llm=Ollama(model='phi3:mini')
@app.route("/")
def home():
    return render_template('index.html')

@app.route("/generate-email" ,methods=["POST"])
def generate_email():
    data=request.json
    prompt=data.get("prompt","")
    if not prompt:
        return jsonify({'Error':'Prompt is required'}),400
    message=[HumanMessage(content=f"Write a professional email based on prompt: {prompt}")]
    result=llm.invoke(message)
    return jsonify({"email":result})


if __name__=='__main__':
    app.run(debug=True)