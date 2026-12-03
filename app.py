from flask import Flask, request
import hashlib

app = Flask(__name__)

@app.route("/")
def home():
    return '''
    <h2>Secure Login System</h2>
    <form method="POST" action="/login">
        Username: <input name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit">
    </form>
    '''

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    with open("users.txt", "a") as f:
        f.write(username + ":" + hashed_password + "\n")

    return "<h3>Password stored securely (hashed)</h3>"

if __name__ == "__main__":
    app.run(debug=True)
