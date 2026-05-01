<<<<<<< HEAD
from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import os
import pandas
import numpy 
app = Flask(__name__)

# ---------------- ENGINE HEALTH LOGIC ----------------
def predict_engine_health(temp, rpm, oil):
    score = 100

    # Temperature effect
    score -= (temp - 70) * 0.5

    # RPM effect
    score -= (rpm / 1000) * 3

    # Oil level effect
    score -= (100 - oil) * 0.4

    if score < 0:
        score = 0

    if score >= 75:
        status = "GOOD ✅"
    elif score >= 50:
        status = "WARNING ⚠️"
    else:
        status = "BAD ❌"

    return score, status


# ---------------- GRAPH FUNCTION ----------------
def create_graph(temp, oil):

    rpm_values = range(1000, 7000, 200)
    health_scores = []

    for rpm in rpm_values:
        score, _ = predict_engine_health(temp, rpm, oil)
        health_scores.append(score)

    plt.figure()
    plt.plot(rpm_values, health_scores)
    plt.xlabel("RPM")
    plt.ylabel("Health Score")
    plt.title("Engine Health vs RPM")
    plt.grid(True)

    graph_path = os.path.join("static","images", "graph.png")
    plt.savefig(graph_path)
    plt.close()


# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    temp = float(request.form.get("temperature"))
    rpm = float(request.form.get("rpm"))
    oil = float(request.form.get("oil"))

    score, status = predict_engine_health(temp, rpm, oil)

    create_graph(temp, oil)

    result = f"Health Score: {round(score,2)} / 100 | Status: {status}"

    return render_template("index.html", result=result, graph=True)


# ---------------- RUN APP ----------------
if __name__ == "__main__":
=======
from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import os
import pandas
import numpy 
app = Flask(__name__)

# ---------------- ENGINE HEALTH LOGIC ----------------
def predict_engine_health(temp, rpm, oil):
    score = 100

    # Temperature effect
    score -= (temp - 70) * 0.5

    # RPM effect
    score -= (rpm / 1000) * 3

    # Oil level effect
    score -= (100 - oil) * 0.4

    if score < 0:
        score = 0

    if score >= 75:
        status = "GOOD ✅"
    elif score >= 50:
        status = "WARNING ⚠️"
    else:
        status = "BAD ❌"

    return score, status


# ---------------- GRAPH FUNCTION ----------------
def create_graph(temp, oil):

    rpm_values = range(1000, 7000, 200)
    health_scores = []

    for rpm in rpm_values:
        score, _ = predict_engine_health(temp, rpm, oil)
        health_scores.append(score)

    plt.figure()
    plt.plot(rpm_values, health_scores)
    plt.xlabel("RPM")
    plt.ylabel("Health Score")
    plt.title("Engine Health vs RPM")
    plt.grid(True)

    graph_path = os.path.join("static","images", "graph.png")
    plt.savefig(graph_path)
    plt.close()


# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    temp = float(request.form.get("temperature"))
    rpm = float(request.form.get("rpm"))
    oil = float(request.form.get("oil"))

    score, status = predict_engine_health(temp, rpm, oil)

    create_graph(temp, oil)

    result = f"Health Score: {round(score,2)} / 100 | Status: {status}"

    return render_template("index.html", result=result, graph=True)


# ---------------- RUN APP ----------------
if __name__ == "__main__":
>>>>>>> 834c8264f5fe7e78f0efb0d9d77943be0aed7932
    app.run(debug=True)