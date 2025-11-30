import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

try:
    message = MIMEMultipart()

    EmailTo = input("Receiver email : ")

    message['From'] = 'eslam@elhosuniy.com'
    message['To'] = EmailTo
    message['Subject'] = input("Enter your Subject: ")

    body = input("Your message : ")
    text_part = MIMEText(body, 'plain')
    message.attach(text_part)

    html_part = MIMEText(f"<p>This is the <b>HTML</b> content</p><div>{body}</div>", 'html')
    message.attach(html_part)

    with open('C:/Users/eslam/Downloads/Final.pdf', 'rb') as attachment:
        file_part = MIMEBase('application', 'octet-stream')
        file_part.set_payload(attachment.read())

        encoders.encode_base64(file_part)

        file_part.add_header('Content-Disposition', 'attachment; filename=mark.pdf')
        message.attach(file_part)

    smtp_server = "elhosuniy.com"   
    port = 587                             

    print("Connecting to server....")

    with smtplib.SMTP(smtp_server, port) as server:
        # server.starttls()  
        server.login('eslam@elhosuniy.com', '12345')

        print("Successfully connected to server.....")
        print(f"Sending email to : {EmailTo}")

        server.sendmail(message['From'], message['To'], message.as_string())

        print(f"Email sent to : {EmailTo}")
        server.quit()

except Exception as e:
    print(e)
