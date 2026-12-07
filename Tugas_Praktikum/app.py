
from flask import Flask, render_template, request, redirect, url_for, Response

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        user = request.form.get('nm', '').strip()

        if not user:
            return render_template(
                'login.html',
                error='Nama wajib diisi.'
            ), 400

        return redirect(url_for('success', name=user))

    user = request.args.get('nm', '').strip()

    if user:
        return redirect(url_for('success', name=user))

    return render_template('login.html')


@app.route('/success/<name>')
def success(name):
    return Response(f'Welcome {name}', mimetype='text/plain')


if __name__ == '__main__':
    app.run(debug=True)
