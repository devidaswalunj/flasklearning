from flask import *
from flask import *

app = Flask(__name__)
app.secret_key="abc"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error=None
    if request.method == 'POST':
        usrn=request.form['txt1']
        pwd=request.form['txt2']
        if pwd!="abc123":
            error="Invalid password"
        else:
            flash("You have successfully logged in")
            return redirect(url_for('index'))

    return render_template('login.html', error=error)


if __name__=='__main__':
    app.run(debug=True)
@app.route('/')
def index():
    return render_template('index.html')
