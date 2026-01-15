from flask import Flask, render_template,request
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'kayalvarshini28@gmail.com'
app.config['MAIL_PASSWORD'] = 'qjgf diqa tplt rcai'  
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

mail = Mail(app)
@app.route('/')
def index():
    return render_template('email.html')
@app.route('/send_email',methods=['post'])
def send_email():
    try:
        recipient=request.form['recipient']
        subject=request.form['subject']
        body=request.form['body']

        recipients = [email.strip() for email in request.form['recipient'].split(',')]

        msg = Message(
            subject=subject,
            sender=app.config['MAIL_USERNAME'],
            recipients=recipients   
        )
        msg.body = body
        msg.html = f"<p>{body}</p>"
        
        mail.send(msg)
        return "✅ Email sent successfully!"

    except Exception as e:
        return f"❌ Error sending email: {e}"
if (__name__ == "__main__"):
    app.run(debug=True, port=8000)

