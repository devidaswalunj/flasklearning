from flask import *

app=Flask(__name__)
app.secret_key="dev001"

@app.route('/home')
def setcookies():
    resp=make_response("<a href='/getvalue' >getvalue</a>")
    session['fname']='mysession'
    return resp

@app.route('/getvalue')
def getsession():
    s=session.get('fname')
    return s


if __name__=="__main__":
    app.run(debug=True)
