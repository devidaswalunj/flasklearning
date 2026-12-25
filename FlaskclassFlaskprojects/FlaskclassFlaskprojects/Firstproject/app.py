from flask import Flask
app = Flask(__name__)


def home():
    return "Good afternoon!"

@app.route('/about')
def about():
    return "Welcome to my first flask app"

@app.route('/contact/<name>')
def contact(name):
    return "Welcome"+name

@app.route('/details/<int:age>')
def details(age):
    return f"Age is {age}"

app.add_url_rule('/home', view_func=home)

if __name__ == '__main__':
    app.run(debug=True)