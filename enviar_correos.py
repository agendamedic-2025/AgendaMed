import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, request, jsonify

app = Flask(__name__)

# Función para enviar el correo de confirmación
def enviar_correo_confirmacion(destinatario, fecha, hora, lugar):
    # Configuración de la cuenta que enviará el correo
    remitente = "tu_correo@gmail.com"
    contraseña = "tu_contraseña_de_app"  # Si usas Gmail, es una contraseña de aplicación

    # Crear el mensaje
    mensaje = MIMEMultipart("alternative")
    mensaje["Subject"] = "Confirmación de cita médica"
    mensaje["From"] = remitente
    mensaje["To"] = destinatario

    texto = f"""
    Estimado paciente:

    Su cita ha sido confirmada.
    Fecha: {fecha}
    Hora: {hora}
    Lugar: {lugar}

    Atentamente,
    AgendaMed
    """
    html = f"""
    <html>
    <body>
        <h2>Confirmación de cita</h2>
        <p><b>Fecha:</b> {fecha}</p>
        <p><b>Hora:</b> {hora}</p>
        <p><b>Lugar:</b> {lugar}</p>
        <br>
        <p>Gracias por utilizar AgendaMed</p>
    </body>
    </html>
    """

    mensaje.attach(MIMEText(texto, "plain"))
    mensaje.attach(MIMEText(html, "html"))

    # Enviar el correo
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remitente, contraseña)
            servidor.sendmail(remitente, destinatario, mensaje.as_string())
        print("Correo enviado correctamente.")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")

# Endpoint de Flask para enviar el correo de confirmación
@app.route("/enviar-confirmacion", methods=["POST"])
def enviar_confirmacion():
    datos = request.get_json()
    nombre = datos["nombre"]
    correo = datos["correo"]
    fecha = datos["fecha"]
    hora = datos["hora"]
    lugar = datos["lugar"]

    try:
        # Usar SMTP_SSL con puerto 465
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login("tu_correo@gmail.com", "tu_contraseña_de_app")

            mensaje = f"""Subject: Confirmación de Cita\n
Hola {nombre},

Su cita ha sido confirmada para:
Fecha: {fecha}
Hora: {hora}
Lugar: {lugar}

Gracias por usar AgendaMed.
"""
            servidor.sendmail("tu_correo@gmail.com", correo, mensaje)
        return jsonify({"exito": True})
    except Exception as e:
        return jsonify({"exito": False, "error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
