from flask import *

app=Flask(__name__)


@app.route('/loginform')
def loginform():
    return render_template('loginform.html')


# @app.route('/login', methods=['POST'])
# def login():
#     username=request.form['username']
#     password=request.form['password']
#     if username=='devidas' and password=='123':
#         return "welcome "+ username
#     else:
#         return "username and password does ot match"


@app.route('/login', methods=['GET'])
def login():
    username=request.args.get('username')
    password=request.args.get('password')
    if username=='devidas' and password=='123':
        return "welcome "+ username
    else:
        return "username and password does ot match"

@app.route('/')
def register():
        return render_template('resister.html')



@app.route('/success', methods=["POST"])
def success():
    if request.method=="POST":
         result=request.form
         return render_template("success.html",result=result)

if __name__=='__main__':
    app.run(debug=True)