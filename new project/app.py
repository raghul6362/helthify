from flask import Flask, render_template, request
import mysql.connector
from risk_model import predict_risk

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kikiraghul12",
    database="pharma_risk"
)

cursor = db.cursor()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    
    name = request.form["name"]
    age = int(request.form["age"])
    blood_group = request.form["blood_group"]
    daily_activities = request.form["daily_activities"]
    bp_level = request.form["bp_level"]
    disease = request.form["disease"]
    tablet = request.form["tablet"]

    # Store in DB (ONLY required fields)
    sql = """
    INSERT INTO patients 
    (name, age, blood_group, daily_activities, bp_level, disease)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (name, age, blood_group, daily_activities, bp_level, disease)

    cursor.execute(sql, values)
    db.commit()

    # Predict risk
    result = predict_risk(age, bp_level, disease, tablet)

    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)