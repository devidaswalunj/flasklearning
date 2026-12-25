from flask import Flask

app=Flask(__name__)


@app.route('/home')
def home():
    return ("GOOD AFTERNOON")


@app.route('/about')
def about():
    return ("this is flask 1st project")


@app.route('/contact/<name>')
def contact(name):
    return ("welcome"+name)


@app.route('/details/<int:age>')
def details(age):
    return f"your age {age} "


if __name__=='__main__':
    app.run(debug=True)