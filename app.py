from flask import Flask,render_template,request,redirect
import sqlite3
from twilio.rest import Client
import random

app = Flask(__name__)
conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
mobile TEXT,
dob TEXT,
aadhar TEXT,
password TEXT,  
gender TEXT
)
""")
conn.commit()
conn.close()


account_sid = "********"
auth_token = "********** "
twilio_number = " *********"

client = Client(account_sid, auth_token)

generated_otp = ""

@app.route("/generate_otp", methods=["POST"])
def generate_otp():
    global generated_otp

    mobile = request.form["mobile"]
    generated_otp = str(random.randint(100000, 999999))

    client.messages.create(
        body=f"Your OTP is {generated_otp}",
        from_=twilio_number,
        to="+91" + mobile
    )

    return "OTP Sent Successfully"



@app.route('/')
def index():
    return render_template("practice2.html")

@app.route('/register.html')
def registration():
    return render_template("register.html")

# @app.route("/")
# def register_page():
#     return render_template("register.html")

@app.route('/home')
def home():
    return render_template("home.html")

@app.route("/register",methods=["POST"])
def register():

   

    name = request.form["name"]
    email = request.form["email"]
    mobile = request.form["mobile"]
    dob = request.form["dob"]
    # aadhar = request.form["aadhar"]
    password = request.form["password"]
    # gender = request.form["gender"]
    otp = request.form["otp"]
    
    if otp != generated_otp:
        return "Invalid OTP"





    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users(name,email,mobile,dob,password)VALUES(?,?,?,?,?)",
        (name,email,mobile,dob,password)

    )
    conn.commit()
    conn.close()
    return "registration successful"


@app.route("/login", methods=["POST"])
def login():

    email = request.form["email"]
    password = request.form["password"]

   
  

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cur.fetchone()

    conn.close()

    if user:
        return redirect("/home")
    else:
        return "Invalid Email or Password"



if __name__=='__main__':
    app.run(debug=True)