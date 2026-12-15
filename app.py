from flask import Flask,render_template,request,redirect,url_for
import pymongo
import os

app = Flask(__name__)


mongo_uri = os.getenv("MONGO_URI")

if not mongo_uri:
    raise RuntimeError("MONGO URI environment variable is not set")

client  = pymongo.MongoClient(mongo_uri)

db = client.test
collection = db["flask-users"]


@app.route("/")
def home():
    return render_template('index.html')
@app.route('/submittodoitem',methods=['POST'])
def submit():
  if request.method == "POST":
    try:
        name = request.form.get("name","").strip()
        description = request.form.get("description","").strip()
        print(name,description)
        if not name and not description:
            raise ValueError("All Fields are required")
        form_data = dict(request.form)
        print(form_data)
        collection.insert_one(form_data)
        return render_template('success.html')
    except Exception as e:
        error = str(e)
        print(error)
  return render_template("index.html", error=error)
   
if __name__ == "__main__":
    app.run(debug=True)


