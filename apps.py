from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for
)

app = Flask(__name__)

messages = []

@app.route("/", methods=["GET", "POST"])
def guestbook():
    if request.method == "POST":
        name = request.form["name"]
        text = request.form["message"]

        messages.append({
            "name": name,
            "text": text
        })

        return redirect(url_for("guestbook"))

    return render_template(
        "index.html",
        messages=messages
    )

if __name__ == "__main__":
    app.run(debug=True)