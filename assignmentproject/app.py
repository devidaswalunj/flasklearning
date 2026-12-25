
from flask import *

app = Flask(__name__)


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        if password == "123":

            resp = make_response(render_template("success.html"))

            resp.set_cookie("fname", email)

            return resp

        else:
            return render_template("login.html",error="Invalid Password")

    return render_template("login.html")


@app.route("/profile")
def profile():


    name = request.cookies.get("fname")

    return render_template("profile.html", name=name)


if __name__ == "__main__":
    app.run(debug=True)
