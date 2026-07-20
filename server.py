"""
Samson Isaac Portfolio — Email Backend Server
Handles contact form submissions and sends:
  1. Confirmation email to the visitor (customer)
  2. Notification email to Samson

Run:  python server.py
Port: 5000  (the static portfolio is served separately on 8766 or just opened as a file)
"""

import smtplib
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, request, jsonify
from flask_cors import CORS

# ─── CONFIG ──────────────────────────────────────────────────────────
SMTP_HOST     = "smtp.gmail.com"
SMTP_PORT     = 587
SMTP_USER     = "samsonisaac1172@gmail.com"
SMTP_PASSWORD = "tfex ilqe bhdw nojc"
OWNER_EMAIL   = "samsonisaac1172@gmail.com"
OWNER_NAME    = "Samson Isaac"
PORTFOLIO_URL = "https://samsonisaac.dev"   # update when hosted
# ─────────────────────────────────────────────────────────────────────

app = Flask(__name__)
CORS(app)   # allow requests from the static portfolio file / any origin


def send_email(to_address: str, subject: str, html_body: str, text_body: str = ""):
    """Send a single email via Gmail SMTP."""
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = f"{OWNER_NAME} <{SMTP_USER}>"
    msg["To"]      = to_address

    if text_body:
        msg.attach(MIMEText(text_body, "plain"))
    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.ehlo()
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, to_address, msg.as_string())


# ── Email templates ────────────────────────────────────────────────────

def customer_html(name: str, message: str, subject: str) -> str:
    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <style>
    body{{margin:0;padding:0;background:#F4F4F4;font-family:'Inter',Arial,sans-serif}}
    .wrap{{max-width:580px;margin:40px auto;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 4px 24px rgba(0,0,0,0.08)}}
    .header{{background:#0A0A0A;padding:36px 40px}}
    .logo{{font-size:2rem;font-weight:800;color:#fff;letter-spacing:-0.04em}}
    .logo span{{color:#9B7BFF}}
    .body{{padding:36px 40px}}
    h2{{font-size:1.3rem;color:#111;margin:0 0 12px}}
    p{{color:#555;line-height:1.75;font-size:0.92rem;margin:0 0 16px}}
    .quote{{background:#F8F8F8;border-left:3px solid #9B7BFF;border-radius:4px;padding:14px 18px;margin:20px 0}}
    .quote p{{color:#333;margin:0}}
    .badge{{display:inline-block;background:#ECFDF5;color:#065F46;font-size:0.72rem;font-weight:600;padding:4px 10px;border-radius:99px;border:1px solid #A7F3D0;margin-bottom:20px}}
    .footer{{background:#F8F8F8;padding:20px 40px;text-align:center;font-size:0.72rem;color:#aaa}}
    .footer a{{color:#9B7BFF;text-decoration:none}}
    .btn{{display:inline-block;background:#0A0A0A;color:#fff;padding:12px 28px;border-radius:99px;font-size:0.85rem;font-weight:600;text-decoration:none;margin-top:8px}}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="header">
      <div class="logo">S<span>I</span></div>
    </div>
    <div class="body">
      <span class="badge">✓ Message Received</span>
      <h2>Hey {name}, thanks for reaching out!</h2>
      <p>I've received your message and will get back to you within <strong>24 hours</strong>. Here's a copy of what you sent:</p>
      <p><strong>Subject:</strong> {subject or "(no subject)"}</p>
      <div class="quote"><p>"{message}"</p></div>
      <p>While you wait, feel free to connect with me on LinkedIn or WhatsApp for a quicker response.</p>
      <a href="https://linkedin.com/in/samsonisaac" class="btn">Connect on LinkedIn</a>
    </div>
    <div class="footer">
      <p>Samson Isaac · Senior QA Engineer &amp; AI Testing Specialist · Chennai, India</p>
      <p><a href="https://wa.me/918248305980">WhatsApp</a> &nbsp;·&nbsp; <a href="mailto:{OWNER_EMAIL}">Email</a> &nbsp;·&nbsp; <a href="https://linkedin.com/in/samsonisaac">LinkedIn</a></p>
    </div>
  </div>
</body>
</html>"""


def owner_html(name: str, email: str, subject: str, message: str) -> str:
    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8"/>
  <style>
    body{{margin:0;padding:0;background:#0A0A0A;font-family:'Inter',Arial,sans-serif}}
    .wrap{{max-width:580px;margin:40px auto;background:#111;border:1px solid #1E1E1E;border-radius:16px;overflow:hidden}}
    .header{{background:#0A0A0A;padding:28px 36px;border-bottom:1px solid #1E1E1E;display:flex;align-items:center;gap:12px}}
    .logo{{font-size:1.6rem;font-weight:800;color:#fff;letter-spacing:-0.04em}}
    .badge{{background:rgba(52,211,153,0.12);color:#34D399;font-size:0.7rem;font-weight:600;padding:4px 10px;border-radius:99px;border:1px solid rgba(52,211,153,0.2)}}
    .body{{padding:32px 36px}}
    .field{{margin-bottom:20px}}
    .field-label{{font-size:0.65rem;color:#555;text-transform:uppercase;letter-spacing:0.1em;font-family:monospace;margin-bottom:6px}}
    .field-value{{font-size:0.92rem;color:#EDEDED;line-height:1.6}}
    .field-value a{{color:#9B7BFF}}
    .message-box{{background:#0A0A0A;border:1px solid #1E1E1E;border-radius:10px;padding:16px 20px;margin-top:8px}}
    .message-box p{{color:#aaa;line-height:1.75;margin:0;font-size:0.88rem}}
    .footer{{background:#0A0A0A;padding:16px 36px;border-top:1px solid #1E1E1E;font-size:0.68rem;color:#444;text-align:center}}
    .reply-btn{{display:inline-block;background:#9B7BFF;color:#fff;padding:10px 24px;border-radius:99px;font-size:0.82rem;font-weight:600;text-decoration:none;margin-top:20px}}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="header">
      <div class="logo">ROOK</div>
      <span class="badge">● New Message</span>
    </div>
    <div class="body">
      <div class="field">
        <div class="field-label">From</div>
        <div class="field-value"><strong style="color:#fff">{name}</strong> &nbsp;<a href="mailto:{email}">{email}</a></div>
      </div>
      <div class="field">
        <div class="field-label">Subject</div>
        <div class="field-value">{subject or "(no subject)"}</div>
      </div>
      <div class="field">
        <div class="field-label">Message</div>
        <div class="message-box"><p>{message}</p></div>
      </div>
      <a href="mailto:{email}?subject=Re: {subject or 'Your message'}" class="reply-btn">↩ Reply to {name}</a>
    </div>
    <div class="footer">Portfolio contact form · samsonisaac.dev · {PORTFOLIO_URL}</div>
  </div>
</body>
</html>"""


# ── Routes ─────────────────────────────────────────────────────────────

@app.route("/send-email", methods=["POST", "OPTIONS"])
def handle_contact():
    if request.method == "OPTIONS":
        return jsonify({"ok": True}), 200

    data = request.get_json(silent=True) or {}
    name    = (data.get("name")    or "").strip()
    email   = (data.get("email")   or "").strip()
    subject = (data.get("subject") or "").strip()
    message = (data.get("message") or "").strip()

    # Basic validation
    if not name or not email or not message:
        return jsonify({"ok": False, "error": "Name, email and message are required."}), 400

    errors = []

    # 1. Confirmation to customer
    try:
        send_email(
            to_address = email,
            subject    = f"Got your message, {name}! — Samson Isaac",
            html_body  = customer_html(name, message, subject),
            text_body  = f"Hi {name},\n\nThanks for reaching out! I'll reply within 24 hours.\n\nYour message:\n\"{message}\"\n\n— Samson Isaac"
        )
    except Exception as e:
        errors.append(f"customer email: {e}")
        print(f"[ERROR] customer email to {email}: {e}")

    # 2. Notification to Samson
    try:
        send_email(
            to_address = OWNER_EMAIL,
            subject    = f"📬 New contact from {name}: {subject or message[:40]}",
            html_body  = owner_html(name, email, subject, message),
            text_body  = f"New contact form submission\n\nFrom: {name} <{email}>\nSubject: {subject}\n\nMessage:\n{message}"
        )
    except Exception as e:
        errors.append(f"owner email: {e}")
        print(f"[ERROR] owner email: {e}")

    if errors:
        return jsonify({"ok": False, "error": "; ".join(errors)}), 500

    print(f"[OK] Emails sent for submission from {name} <{email}>")
    return jsonify({"ok": True, "message": "Emails sent successfully."})


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "server": "Samson Portfolio Email Backend"})


if __name__ == "__main__":
    print("=" * 55)
    print("  Samson Isaac Portfolio -- Email Backend")
    print("  Running on http://localhost:5000")
    print("  POST /send-email  <- contact form endpoint")
    print("=" * 55)
    app.run(host="0.0.0.0", port=5000, debug=False)
