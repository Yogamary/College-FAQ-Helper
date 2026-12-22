from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = ""
    if request.method == "POST":
        question = request.form.get("question", "")
        if question.strip():
            result = "You asked: " + question

    return render_template(
        "index.html",
        question=question,
        result=result
    )
@app.route("/about")
def about():
    return "<h1>About</h1><p>This is a simple FAQ Helper for College Students</p><p>Built by Yogamary</p>"
if __name__ == "__main__":
    app.run(debug=True)
  