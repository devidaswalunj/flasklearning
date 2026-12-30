from flask import *
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.secret_key="abc"

db = SQLAlchemy(app)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    dname = db.Column(db.String(50))
    def __init__(self, id,dname):
        self.id = id
        self.dname = dname

with app.app_context():
    db.create_all()

@app.route('/list')
def listdept():
    dept=Department.query.all()
    return render_template('listdept.html',dept=dept)

@app.route('/insert',methods=['GET','POST'])
def insert():
    if request.method == 'POST':
        iid= request.form.get('txt1')
        dnm= request.form.get('txt2')
        if iid == '' or dnm == '':
            pass
        else:
            dept=Department(id=iid,dname=dnm)
            db.session.add(dept)
            db.session.commit()

    return render_template('insert.html')
@app.route('/update/<id>', methods=['POST', 'GET'])
def updateid(id):
    dp=Department.query.get(id)
    if request.method=="POST":
        dp.id=request.form.get("txt1")
        dp.dname=request.form.get("txt2")
        dp.session.commit()
        return redirect(url_for('listdept'))


    return render_template("list.html", dept=dp)

@app.route('/delete/<id>',methods=['POST', 'GET'])
def delete(id):
    dp=Department.query.get(id)
    dp.delete(id)
    dp.session.commit()
    return redirect(url_for('listdept'))


if __name__ =='__main__':
    app.run(debug=True)

