from models.Email import Email
from models.Link import Link
from checkers.warning_words import getWarning
from checkers.link_checker import getLink


my_link = Link("www.paypal.com", "http://paypal.com/verify")

results = getLink(my_link)
print(results)

