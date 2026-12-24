from models.email_message import Email


email = Email("Hello", "how is it going")
print(email.subject + email.body)