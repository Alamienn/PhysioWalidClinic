from flask import Flask, render_template, request, redirect, url_for
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# Replace with your email settings
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_USER = "alamiinabubakar715@gmail.com"
EMAIL_PASS = "AlaminADO10"
RECEIVER_EMAIL = "alamiinabubakar715@gmail.com"  # where you want messages sent

@app.route("/")
def home():
    return render_template("physio.html")

@app.route("/consultation", methods=["POST"])
def consultation():
    name = request.form["name"]
    email = request.form["email"]
    date = request.form["date"]
    message = request.form["message"]

    # Prepare email
    subject = f"New Consultation Request from {name}"
    body = f"""
    Name: {name}
    Email: {email}
    Preferred Date: {date}
    Message: {message}
    """

    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.send_message(msg)
        return "Consultation request submitted successfully!"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
