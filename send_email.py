# import smtplib
# sender_email = 'ernestugbaja1098@gmail.com'
# receiver_email = 'ukohozioma23@gmail.com'
# password = 'Chukwudi2009'
# message = """\\
# subject = 'web email class'
# hello students today is web mail application class sorry for those that are not in class
# thanks
# """
# with smtplib.SMTP('smtp.gmail.com', 587) as server:
#     server.starttls()
#     server.login(sender_email, password)
#     server.sendmail(sender_email, receiver_email, message)
#     server.quit()
#
#     print('email sent successfully')







import smtplib
from email.message import EmailMessage

sender_email = 'ernestugbaja1098@gmail.com'
receiver_email = 'ukohozioma23@gmail.com'

password = 'YOUR_GMAIL_APP_PASSWORD'

message = EmailMessage()
message['Subject'] = 'Web Email Class'
message['From'] = sender_email
message['To'] = receiver_email

message.set_content("""
Hello students,

Today is web mail application class.
Sorry for those that are not in class.

Thanks.
""")

with smtplib.SMTP('smtp.gmail.com', 587) as server:
    server.starttls()
    server.login(sender_email, password)
    server.send_message(message)

print('Email sent successfully')
