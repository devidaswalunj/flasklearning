from flask  import  *

app=Flask(__name__)

@app.route('/cookies')
def cookies():
    resp=make_response(render_template('set_cookies.html'))
    resp.set_cookie('fname','dev')
    return resp

@app.route("/getcookies")
def getcookies():
    name=request.cookies.get('fname')
    return f"cookies is {name}"


if __name__=='__main__':
    app.run(debug=True)