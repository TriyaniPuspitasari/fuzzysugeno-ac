from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = None

    if request.method == "POST":
        suhu = float(request.form["suhu"])
        luas = float(request.form["luas"])
        orang = int(request.form["orang"])

        # ===============================
        # Fuzzy Sugeno (sederhana)
        # ===============================
        hasil = round(
            24 
            - (suhu - 25) * 0.3 
            - (luas / 50) 
            - (orang * 0.2),
            1
        )

        # batas aman suhu AC
        hasil = max(16, min(30, hasil))

    return render_template("index.html", hasil=hasil)

if __name__ == "__main__":
    app.run(debug=True)
