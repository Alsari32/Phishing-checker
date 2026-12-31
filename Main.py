from models.Email import Email
from models.Link import Link
from checkers.warning_words import getWarning
from checkers.link_checker import getLink
from checkers.link_checker import getLinks



carLink = Link("www.paypal.com", "http://paypa1-login.xyz/verify")
bikeLink = Link("car.com", "http://car-login.xyz/verify")

my_link = [carLink,bikeLink]

email = Email("hello how is going", "cars", my_link)  

results = getLink(carLink)  
print(results)

print(getLinks(email))
