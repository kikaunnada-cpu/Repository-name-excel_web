from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

df = pd.read_excel("data.xlsx", dtype=str)

@app.route("/", methods=["GET","POST"])
def index():
    result = None
    
    if request.method == "POST":
        cid = request.form["citizen_id"]
        result = df[df["citizen_id"] == cid]

    return render_template("index.html", result=result)

app.run(debug=True)