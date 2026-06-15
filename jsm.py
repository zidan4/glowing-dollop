from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/')
def hello():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    # Here you can add code to save the data to a database or perform other actions
    return render_template('success.html', name=name, email=email)


if __name__ == '__main__':
  app.run(debug=True)