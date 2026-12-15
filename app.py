from flask import Flask,Response
import json
import os

app = Flask("__name__")

@app.route('/')
def home():
    return "Hello World"

@app.route('/api',methods=['GET'])
def backendFile():
    
    file = open("data.json","r")
    data = file.read()
    return Response(data,mimetype='application/json')

if __name__ == "__main__":
    app.run(debug='True')
