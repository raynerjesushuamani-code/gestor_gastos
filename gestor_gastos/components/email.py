import os
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


SMTP_HOST = os.environ.get("SMTP_HOST", "")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASS = os.environ.get("SMTP_PASS", "")
SMTP_FROM = os.environ.get("SMTP_FROM", SMTP_USER)
APP_URL = os.environ.get("APP_URL", "http://localhost:3000")


def enviar_email_recuperacion(email_destino: str, token: str) -> bool:
    if not SMTP_HOST or not SMTP_USER:
        print(
            f"[MODO DESARROLLO] Token de recuperación para {email_destino}: "
            f"{APP_URL}/restablecer?token={token}"
        )
        return True

    enlace = f"{APP_URL}/restablecer?token={token}"

    msg = MIMEMultipart("alternative")
    msg["From"] = SMTP_FROM
    msg["To"] = email_destino
    msg["Subject"] = "Recupera tu contraseña - Gestor de Gastos"

    html = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f8fafc; padding: 20px;">
        <div style="max-width: 480px; margin: 0 auto; background: white; border-radius: 16px; padding: 32px; box-shadow: 0 4px 24px rgba(0,0,0,0.06);">
            <h2 style="color: #2563EB; text-align: center;">Gestor de Gastos</h2>
            <p style="color: #1e293b; font-size: 16px;">Hola,</p>
            <p style="color: #1e293b; font-size: 16px;">
                Recibimos una solicitud para restablecer tu contraseña.
                Haz clic en el botón de abajo para crear una nueva contraseña:
            </p>
            <div style="text-align: center; margin: 24px 0;">
                <a href="{enlace}"
                   style="background-color: #2563EB; color: white; padding: 12px 32px;
                          text-decoration: none; border-radius: 10px; font-size: 16px;
                          font-weight: 600;">
                    Restablecer contraseña
                </a>
            </div>
            <p style="color: #64748b; font-size: 14px;">
                Este enlace expirará en 1 hora. Si no solicitaste este cambio,
                puedes ignorar este mensaje de forma segura.
            </p>
            <p style="color: #64748b; font-size: 12px; text-align: center; margin-top: 24px;">
                Gestor de Gastos &copy; 2026
            </p>
        </div>
    </body>
    </html>
    """

    texto_plano = (
        f"Restablece tu contraseña en: {enlace}\n"
        "Este enlace expirará en 1 hora.\n"
        "Si no solicitaste este cambio, ignora este mensaje."
    )

    msg.attach(MIMEText(texto_plano, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            if SMTP_PORT != 25:
                server.starttls()
                server.ehlo()
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(SMTP_FROM, email_destino, msg.as_string())
        return True
    except Exception as e:
        print(f"Error al enviar email: {e}")
        return False


def enviar_email_eliminacion(email_destino: str, fecha_baja: str) -> bool:
    try:
        fecha = datetime.fromisoformat(fecha_baja)
        fecha_str = fecha.strftime("%d/%m/%Y")
    except (ValueError, TypeError):
        fecha_str = fecha_baja

    if not SMTP_HOST or not SMTP_USER:
        print(
            f"[MODO DESARROLLO] Solicitud de eliminación para {email_destino}: "
            f"se eliminará el {fecha_str}. "
            f"Inicia sesión en {APP_URL}/login para cancelar."
        )
        return True

    msg = MIMEMultipart("alternative")
    msg["From"] = SMTP_FROM
    msg["To"] = email_destino
    msg["Subject"] = "Confirmación de eliminación de cuenta - Gestor de Gastos"

    html = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color: #f8fafc; padding: 20px;">
        <div style="max-width: 480px; margin: 0 auto; background: white; border-radius: 16px; padding: 32px; box-shadow: 0 4px 24px rgba(0,0,0,0.06);">
            <h2 style="color: #2563EB; text-align: center;">Gestor de Gastos</h2>
            <p style="color: #1e293b; font-size: 16px;">Hola,</p>
            <p style="color: #1e293b; font-size: 16px;">
                Recibimos una solicitud para eliminar tu cuenta y todos tus datos asociados.
            </p>
            <p style="color: #1e293b; font-size: 16px;">
                <strong>Tu cuenta será eliminada permanentemente el {fecha_str}.</strong>
            </p>
            <p style="color: #64748b; font-size: 14px;">
                Si no solicitaste esta eliminación o cambiaste de opinión,
                inicia sesión antes de esa fecha para cancelar el proceso.
            </p>
            <div style="text-align: center; margin: 24px 0;">
                <a href="{APP_URL}/login"
                   style="background-color: #2563EB; color: white; padding: 12px 32px;
                          text-decoration: none; border-radius: 10px; font-size: 16px;
                          font-weight: 600;">
                    Cancelar eliminación
                </a>
            </div>
            <p style="color: #64748b; font-size: 12px; text-align: center; margin-top: 24px;">
                Gestor de Gastos &copy; 2026
            </p>
        </div>
    </body>
    </html>
    """

    texto_plano = (
        f"Solicitud de eliminación de cuenta recibida.\n"
        f"Tu cuenta se eliminará permanentemente el {fecha_str}.\n"
        f"Si no solicitaste esto, inicia sesión en {APP_URL}/login para cancelar."
    )

    msg.attach(MIMEText(texto_plano, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            if SMTP_PORT != 25:
                server.starttls()
                server.ehlo()
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(SMTP_FROM, email_destino, msg.as_string())
        return True
    except Exception as e:
        print(f"Error al enviar email de eliminación: {e}")
        return False
