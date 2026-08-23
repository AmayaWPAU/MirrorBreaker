import os
import pyotp
import qrcode
import io
import base64
from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-this-in-production"
app.permanent_session_lifetime = timedelta(minutes=30)

# ----- In-memory "database" (for lab purposes only) -----
users = {
    "testuser": {
        "password": "Password123!",
        "totp_secret": pyotp.random_base32()
    }
}

# ----- Routes -----

@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = users.get(username)

        if user and user["password"] == password:
            session["pending_user"] = username
            return redirect(url_for("mfa"))
        else:
            flash("Invalid username or password")
            return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/mfa", methods=["GET", "POST"])
def mfa():
    pending_user = session.get("pending_user")

    if not pending_user:
        return redirect(url_for("login"))

    user = users.get(pending_user)
    totp = pyotp.TOTP(user["totp_secret"])

    print("CURRENT CODE:", totp.now())  # remove later, dev helper only

    if request.method == "POST":
        code = request.form.get("code")

        if totp.verify(code):
            session.permanent = True
            session["logged_in_user"] = pending_user
            session.pop("pending_user", None)
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid MFA code")
            return redirect(url_for("mfa"))

    # Generate QR code for first-time setup
    provisioning_uri = totp.provisioning_uri(
        name=pending_user, issuer_name="MirrorBreaker Lab"
    )
    img = qrcode.make(provisioning_uri)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    qr_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    return render_template("mfa.html", qr_code=qr_base64, secret=user["totp_secret"])


@app.route("/dashboard")
def dashboard():
    username = session.get("logged_in_user")

    if not username:
        return redirect(url_for("login"))

    return render_template("dashboard.html", username=username)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)