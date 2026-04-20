import smtplib
import mimetypes
from email.message import EmailMessage


PASSWORD = "epxgdgftyskdyzcr"
SENDER = "andres.salazarg3101@gmail.com"
RECEIVER = "andres.salazarg3101@gmail.com"

def send_email(image_path):
    print("Sending email function started")
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey, we just saw a new customer!")

    with open(image_path, 'rb') as file:
        content = file.read()

    mime_type, _ = mimetypes.guess_type(image_path)
    maintype, subtype = mime_type.split('/')

    email_message.add_attachment(content, maintype="image", subtype=subtype)

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    print("Send email function ended")

if __name__ == "__main__":
    send_email(image_path="images/19.png")