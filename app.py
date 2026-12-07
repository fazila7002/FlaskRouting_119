from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

USERS = {
    "fazila": "119",
    "admin": "flask123",
}
@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["nm"]
        password = request.form["pw"]

        if USERS.get(user) == password:
            return redirect(url_for("success", name=user))

        return render_template("login.html",
                               error="Username atau password salah!")
    return render_template("login.html")


@app.route("/success/<name>")
def success(name):
    return render_template("success.html", name=name)


if __name__ == "__main__":
    app.run(debug=True)