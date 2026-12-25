from flask import *
from werkzeug.utils import secure_filename

app=Flask(__name__, template_folder='Templates')

@app.route('/')
def upload():
    return render_template('uploadfile.html')


@app.route('/getfile', methods=['GET', 'POST'])
@app.route('/success', methods=['GET', 'POST'])
def getfile():
    if request.method=='POST':
        f=request.files.get('file')
        if not f or not f.filename:
            return "No file selected", 400
        filename=secure_filename(f.filename)
        if not filename:
            return "Invalid filename", 400
        f.save(filename)
        return render_template('success.html', name=filename)
    else:
        return "try again"

if __name__=="__main__":
    app.run(debug=True)