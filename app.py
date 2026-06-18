from flask import Flask, render_template, request

app = Flask(__name__)

NOTE_FILE = "notes.txt"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        note = request.form["note"]

        with open(NOTE_FILE, "a") as file:
            file.write(note + "\n")

    try:
        with open(NOTE_FILE, "r") as file:
            notes = file.readlines()
    except FileNotFoundError:
        notes = []

    return render_template("index.html", notes=notes)

if __name__ == "__main__":
    app.run(debug=True)
