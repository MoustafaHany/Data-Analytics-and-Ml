from flask import Flask, render_template, request
from model import predict_price

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    price = None
    if request.method == "POST":
        size = float(request.form["size"])
        price = predict_price(size)

    return render_template("index.html", price=price)

if __name__ == "__main__":
    app.run(debug=True)
