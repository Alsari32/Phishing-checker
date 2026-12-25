from models.email_message import Email
from checkers.warning_words import getWarning

email = Email("password", "link")

result = getWarning(email)
print(result)
    

