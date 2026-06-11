from flask import Flask, request, session, redirect
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"

users = {}

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        users[username] = password
        return "Registration Successful"

    return '''
    <form method="post">
    Username:<input name="username"><br>
    Password:<input type="password" name="password"><br>
    <input type="submit">
    </form>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and check_password_hash(users[username], password):
            session['user'] = username
            return "Login Successful"

        return "Invalid Credentials"

    return '''
    <form method="post">
    Username:<input name="username"><br>
    Password:<input type="password" name="password"><br>
    <input type="submit">
    </form>
    '''

@app.route('/logout')
def logout():
    session.pop('user', None)
    return "Logged Out"

if __name__ == "__main__":
    app.run()
