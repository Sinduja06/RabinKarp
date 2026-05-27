from flask import Flask, render_template
import time

app = Flask(__name__, template_folder='../templates')

def rabin_karp(text, pattern, d=256, q=101):

    n = len(text)
    m = len(pattern)

    h = pow(d, m - 1) % q

    p = 0
    t = 0

    result = []

    for i in range(m):

        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for s in range(n - m + 1):

        if p == t:

            if text[s:s+m] == pattern:
                result.append(s)

        if s < n - m:

            t = (
                d * (t - ord(text[s]) * h)
                + ord(text[s + m])
            ) % q

            if t < 0:
                t += q

    return result

@app.route('/')

def home():

    f = open("input1.txt", "r")
    f2 = open("pattern.txt", "r")

    text = f.read().strip()
    pattern = f2.read().strip()

    stime = time.time()

    result = rabin_karp(text, pattern)

    etime = time.time()

    execution_time = etime - stime

    return render_template(
        "index.html",
        text=text,
        pattern=pattern,
        result=result,
        txtlen=len(text),
        patlen=len(pattern),
        exetime=execution_time
    )

if __name__ == "__main__":
    app.run(debug=True)