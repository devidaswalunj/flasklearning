from flask import *

app = Flask(__name__)

@app.route('/table/<num>')
def table(num):
    return render_template("tableofnum.html", n=num)

@app.route('/admin/<uname>/<uage>')
def admin(uname,uage):
    return render_template('admin.html',name=uname,age=uage)

@app.route('/staff')
def staff():
    return 'staff'

@app.route('/employee')
def employee():
    return 'employee'

# @app.route('/admin')
# def admin():
#     return 'admin'
#
# @app.route('/staff')
# def staff():
#     return 'staff'
#
# @app.route('/employee')
# def employee():
#     return 'employee'

@app.route('/user/<name>')
def user(name):
    if name == 'admin':
        return redirect(url_for('admin'))
    if name == 'staff':
        return redirect(url_for('staff'))
    if name == 'employee':
        return redirect(url_for('employee'))

if __name__ == '__main__':
         app.run(debug=True)