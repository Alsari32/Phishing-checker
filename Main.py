from models.Email import Email
from checkers.warning_words import getWarning

email = Email("Your password was changed" ," and a link popt out")

result = getWarning(email)
print(result)
    

