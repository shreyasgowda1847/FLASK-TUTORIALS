from flask import Flask, request, render_template
from pyexpat.errors import messages

app=Flask(__name__)
@app.route('/')
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method=="POST":
        name=request.form.get("firstname")
        email=request.form.get("email")
        messages=request.form.get("message")
        return f"Name:{name}\n,Email:{email}\n,Messages:{messages}"
    return render_template("contact.html")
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


if __name__=='__main__':
    app.run(debug=True)