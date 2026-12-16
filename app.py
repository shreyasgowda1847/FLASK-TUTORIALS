from flask import Flask, request, render_template, redirect, url_for, flash, session

import os
from dotenv import load_dotenv
load_dotenv()
app=Flask(__name__)
UPLOAD_FOLDER="uploads"
os.makedirs(UPLOAD_FOLDER,exist_ok=True)
app.secret_key=os.getenv("SECRET_KEY")
@app.route('/')
def home():
    app_name = os.getenv("APP_NAME")
    return f"welcome {app_name}"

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

"""404 and 500 error"""
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"), 500
# @app.route("/test")
# def test():
#     result=10/0
#     return render_template("test.html",result=result)

"""file upload"""
@app.route("/upload", methods=["GET","POST"])
def upload():
    if request.method=="POST":
        file=request.files.get("file")
        if not file:
            return "please select file"
        if file.filename=="":
            return "please select file"
        file.save(os.path.join(UPLOAD_FOLDER,file.filename))
        return "file uploaded successfully"
    return render_template("upload.html")

"""environmental variable"""
@app.route("/check")
def check():
    app_name=os.getenv("APP_NAME")
    return f"welcome {app_name}"

"""Blueprint"""
from users.routes import users_bp
app.register_blueprint(users_bp)
if __name__=='__main__':
    app.run(debug=True)