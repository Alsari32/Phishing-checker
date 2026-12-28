from models.Email import Email
from models.Link import Link
from checkers.warning_words import getWarning

email = Email("Your password was changed", " and a link popt out", [])

result = getWarning(email)
print(result)

my_link = Link("www.paypal.com", "http://paypa1-login.xyz/verify")
email = Email("Verify your account", "Click the link below.", [my_link])

print(email.links[0].real_url)