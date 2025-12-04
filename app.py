from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def exibir_home():
    return render_template("home.html")

@app.route("/sobre")
def sobre():
    return render_template("desafio.html")

if __name__ == "__main__":
    app.run(debug=True)