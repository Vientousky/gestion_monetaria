import smtplib
from email.message import EmailMessage

from .settings import setting


def send_login_code(to: str, code: str) -> None:
    if setting.smtp_host is None:
        print(f"[DEV] Código para {to}: {code}")
        return

    msg = EmailMessage()
    msg["Subject"] = "Tu código de acceso"
    msg["From"] = setting.smtp_from
    msg["To"] = to
    msg.set_content(f"Tu código es: {code}\nExpira en 10 minutos.")

    with smtplib.SMTP(setting.smtp_host, setting.smtp_port) as smtp:
        smtp.starttls()
        if setting.smtp_user and setting.smtp_password:
            smtp.login(setting.smtp_user, setting.smtp_password)
        smtp.send_message(msg)
