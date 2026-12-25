def getWarning(email):
    
    suspiciousWord = ["Password","link","free","click"]

    emailCheck = email.subject + " " + email.body

    found = []

    for word in suspiciousWord:
        
            if word.lower() in emailCheck.lower():
        
                found.append(word)

    return found