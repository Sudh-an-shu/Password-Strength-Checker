from flask import Flask, render_template, request
from password_checker import check_password

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    strength = None
    feedback = []

    if request.method == "POST":

        password = request.form.get("password", "")

        if password == "":
            feedback = ["Please enter a password."]
        else:
            strength, feedback = check_password(password)

    return render_template(
        "index.html",
        strength=strength,
        feedback=feedback
    )

if __name__ == "__main__":
    app.run(debug=True)