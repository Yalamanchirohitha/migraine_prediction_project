from flask import Flask, render_template, request
from predict import predict_migraine

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        data = [
            float(request.form["Age"]),
            float(request.form["Duration"]),
            float(request.form["Frequency"]),
            float(request.form["Location"]),
            float(request.form["Character"]),
            float(request.form["Intensity"])
        ]

        result = predict_migraine(data)

        prediction = "Migraine Detected" if result == 1 else "No Migraine"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)