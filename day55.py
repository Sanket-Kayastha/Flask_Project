from flask import Flask
import random

app = Flask(__name__)

# print(random.__name__)

'''Making Python Decorator'''
def make_bold(function):
    def wrapper_function():
        return "<b>"+function()+"</b>"
    return wrapper_function 

def make_emphasis(function):
    def wrapper():
        return "<em>"+function()+"</em>"
    return wrapper

def make_underline(function):
    def wrapper():
        return "<u>"+function()+"</u>"
    return wrapper

# print(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/bold")
@make_bold
@make_emphasis
@make_underline
def bold():
    return "<p>Its means Kuch bhi</p>"

@app.route("/bye")
def bye_func():
    return "<p>Say Bye!</p>"

@app.route("/<name>")
def greet(name):
    return f"<h1 style='text-align:center'>Hello there {name}</h1>"\
    "<p>How are you!</p>"\
    "<img src='https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExN3FpMDh5eTRwNXJucHZubjB4czRwemd6Nnpjc3l5MnBvMzhteWg2OCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/nk2C49mUNljb1scZgY/giphy.gif'>"

if __name__ == "__main__":
    app.run(debug=True)