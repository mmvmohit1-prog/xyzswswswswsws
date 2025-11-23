from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_input = request.form.get("comment", "")
        # ❌ Vulnerable: directly embedding user input into HTML
        return f"<p>You said: {user_input}</p>"
    return '''
        <form method="post">
            <input name="comment">
            <input type="submit">
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)
