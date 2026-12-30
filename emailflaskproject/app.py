
from flask import *
from flask_mail import  *
from random import *

app = Flask(__name__)

# Gmail SMTP Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False

app.config['MAIL_USERNAME'] = 'devidaswalunj623@gmail.com'
app.config['MAIL_PASSWORD'] = 'ulcu eyxg hpdm fjua'

app.config['MAIL_DEFAULT_SENDER'] = 'devidaswalunj623@gmail.com'

mail = Mail(app)

x=randint(100000, 999999)

print(x)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/index", methods=['POST', 'GET'])
def index():
     if request.method=="POST":
          email=request.form.get('email')
          msg = Message(subject="Test Mail",  sender=app.config['MAIL_DEFAULT_SENDER'], recipients=[email])
          msg.body =f"we facing technical issue use this otp: 123" #f"your otp is:{x}"
          mail.send(msg)
          return render_template('verify.html')
     else:
        pass
     return render_template('index.html')


@app.route("/verify", methods=["POST"])
def verify():
    otp=request.form.get('otp')
    if otp=='123':
        return "otp verify"
    else :
        message="wrong otp"
        return render_template("verify.html",message=message)

# # Send Email
# @app.route('/send')
# def sendmail():

#     msg = Message(
#         subject="Test Mail",  sender=app.config['MAIL_DEFAULT_SENDER'], recipients=['karankhile07@gmail.com'])

#     msg.body = "Hello, how are you?"

#     mail.send(msg)

#     return "Flask Mail Configuration Successful!"







if __name__ == '__main__':
    app.run(debug=True)
