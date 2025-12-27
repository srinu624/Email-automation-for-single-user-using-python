import smtplib
#connects python to the email server
from email.message import EmailMessage
#Emailmessage creates and formats the email content
msg=EmailMessage()
#creates an empty email container
msg["From"]="smajji162@gmail.com"#defines who send the mail 
msg["To"]="maheshkasi2003@gmail.com"#Defines who receives the mail
#msg["subject"]="Email autmatuion for single user using python"#sets the email subject
msg["subject"]="Happy New Year...!"
#msg.set_content("Hello, this email is sent automatically using Python.")#Adds the message content (body of the email)
msg.set_content("Happy New year, Welcoming the new year....!")

########for writing the code for server:
server=smtplib.SMTP("smtp.gmail.com", 587)#connects to gmail SMTP(simple mail transfer protocol) and 587 is the secure TLS port
server.starttls()#for security purpose
server.login("smajji162@gmail.com", "ifdz rcfh vzhw boub")#it is the 16 digit app password
server.send_message(msg)
server.quit()
print("Successfully sent mail...!")