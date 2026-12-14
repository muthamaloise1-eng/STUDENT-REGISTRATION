
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():
    # Receive student information
    student_name = request.form.get("name")
    
    # Display a success message
    return f"Registration successful! Welcome, {student_name}."


if __name__ == "__main__":
    app.run(debug=True)
