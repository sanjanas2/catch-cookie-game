from flask import Flask, render_template, jsonify

app = Flask(__name__)

score = 0

@app.route("/")
def start():
    return render_template("start.html")

@app.route("/game")
def game():
    global score
    score = 0   # reset score when new game starts
    return render_template("index.html")

@app.route("/instructions")
def instructions():
    return render_template("instructions.html")
    

@app.route("/click")
def click():
    global score
    score += 1
    return jsonify({"score": score})

if __name__ == "__main__":
    app.run()

