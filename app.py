from flask import Flask, request, render_template, redirect, url_for, flash, session
from pyexpat.errors import messages
from setuptools.package_index import user_agent

app=Flask(__name__)
app.secret_key="change-this-in-prod"
@app.route('/')
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method=="POST":
        fname=request.form.get("firstname","").strip()
        lname=request.form.get("lastname","").strip()
        email=request.form.get("email","").strip()
        age=request.form.get("age","").strip()

        if not fname:
            flash("Name is required","danger")
            return redirect(url_for("contact"))
        if not lname:
            flash("lastName is required", "danger")
            return redirect(url_for("contact"))
        if not email:
            flash("email is required", "danger")
            return redirect(url_for("contact"))
        if not age:
            flash("age is required", "danger")
            return redirect(url_for("contact"))
        if not age.isdigit():
            return "age must be number"
        flash("Registration successful", "success")
    return render_template("contact.html")
@app.route("/success")
def success():
    return "Registration successful"
"""int  converter"""
@app.route("/name/<int:age>")
def name(age):
    return f"your age {age}"

"""float  converter"""
@app.route("/price/<float:amount>")
def price(amount):
    return f"your amount{amount}"

"""string(default)  converter"""
@app.route("/view/<string:you>")
def view(you):
    return f"your name {you}"

"""UUID converter"""
@app.route("/unique/<uuid:you>")
def unique(you):
    return f"UUID:{you}"

"""query arguments"""
@app.route("/search")
def search():
    names=request.args.get("names","guest")
    course=request.args.get("course","unknown")
    return f"your name {names} course {course}"
"""session and cookies"""
@app.route("/login")
def login():
    session["username"]="Raj"
    return "login successful"
@app.route("/dashboard")
def dashboard():
    username=session.get("username")
    if not username:
        return "login first"
    return f"welcome {username}"

@app.route("/logout")
def logout():
    session.pop("username")
    return "logout successful"
if __name__=='__main__':
    app.run(debug=True)