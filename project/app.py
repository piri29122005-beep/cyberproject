from flask import Flask, render_template, request, redirect
import hashlib

app = Flask(__name__)

# Hash function
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Home redirect
@app.route("/")
def home():
    return redirect("/login")

# Register route
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        hashed = hash_password(password)

        with open("users.txt", "a") as f:
            f.write(username + "," + hashed + "\n")

        return "Registered Successfully! <a href='/login'>Login</a>"

    return render_template("register.html")

# Login route
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        hashed = hash_password(password)

        try:
            with open("users.txt", "r") as f:
                for line in f:
                    user, stored_hash = line.strip().split(",")

                    if user == username and stored_hash == hashed:
                        return "Login Successful"
        except FileNotFoundError:
            return "No users found. Please register first."

        return "Invalid Credentials"

    return render_template("login.html")

# Run app
if __name__ == "__main__":
    app.run(debug=True)