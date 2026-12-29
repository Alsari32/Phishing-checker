from urllib.parse import urlparse

def getLink(link):
    real_link = urlparse(link.real_url).netloc

    shown_link = link.shown_text
    if not shown_link.startswith("http"):
        shown_link = "http://" + shown_link
    shown_link = urlparse(shown_link).netloc

    real_link = real_link.removeprefix("www.") 
    shown_link = shown_link.removeprefix("www.") 
    if real_link != shown_link:
        return real_link