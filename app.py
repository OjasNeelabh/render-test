from flask import Flask, render_template, request

import numpy as np
from scipy import stats
from statistics import stdev

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    result = None

    if request.method == "POST":

        sample1 = request.form["sample1"]
        sample2 = request.form["sample2"]
        alternative = request.form["alternative"]

        a = [float(x.strip()) for x in sample1.split(",")]
        b = [float(x.strip()) for x in sample2.split(",")]

        xbar1 = np.mean(a)
        xbar2 = np.mean(b)

        sd1 = stdev(a)
        sd2 = stdev(b)

        n1 = len(a)
        n2 = len(b)

        df = n1 + n2 - 2

        se = np.sqrt((sd1**2)/n1 + (sd2**2)/n2)

        tcal = (xbar1 - xbar2) / se

        if alternative == "two-sided":
            p_value = 2 * (1 - stats.t.cdf(abs(tcal), df))
        elif alternative == "less":
            p_value = stats.t.cdf(tcal, df)
        else:
            p_value = 1 - stats.t.cdf(tcal, df)

        result = {
            "t": round(tcal,4),
            "p": round(p_value,6)
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)