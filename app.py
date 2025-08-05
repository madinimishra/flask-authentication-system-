from flask import Flask, render_template, request

app = Flask(__name__)


users = {}

@app.route('/')
def home():
    return render_template('join.html')

@app.route('/signin', methods=['POST'])
def signin():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username][0] == password:
        role = users[username][1]
        return f"Logged in successfully. Registered as {role}."
    else:
        error = "Invalid login credentials"
        return render_template('join.html', error=error)

@app.route('/participants')
def participants():
    return render_template('participants.html')

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    password = request.form['password']
    role = request.form.get('role')

    if username in users:
        existing_role = users[username][1]
        error = f"Already signed up as {existing_role}."
        return render_template('participants.html', error=error)

    users[username] = (password, role)
    return f"Successfully registered as {role}."

if __name__ == '__main__':
    app.run(debug=True)
