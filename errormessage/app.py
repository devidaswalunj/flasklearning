from flask import *

app=Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')
@app.route("/login",methods=['POST','GET'])
def login():
    error=None
    if request.method=='POST':
        usern=request.form['username']
        password=request.form['password']

        if password!='abc123':
            error="login unsuccefully"
        else:
            error='login successfull'
    else:
        pass
    return render_template('login.html', error=error)


if __name__=='__main__':
    app.run(debug=True)
