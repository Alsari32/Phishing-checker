from urllib.parse import urlparse

def getLink(link):
    shown_link = link.shown_text

    # plain words like "Click here" aren't an address, so there's nothing to compare
    if " " in shown_link or "." not in shown_link:
        return None

    if not shown_link.startswith("http"):
        shown_link = "http://" + shown_link

    real_link = urlparse(link.real_url).netloc.lower().removeprefix("www.")
    shown_link = urlparse(shown_link).netloc.lower().removeprefix("www.")

    if real_link != shown_link:
        return real_link

def getLinks(email):
    suspicious = []
    for link in email.links:
        result = getLink(link)
        if result is not None:
            suspicious.append(result)
    return suspicious
    