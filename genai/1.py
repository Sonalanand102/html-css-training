def is_spam(text):
     bad_words = ["free", "winner", "prize", "click"]   
     return any(word in text.lower() for word in bad_words)

print(is_spam("Click here to claim your FREE prize"))  # True
print(is_spam("Are you free for lunch today?"))        # True: false positive
print(is_spam("Cl1ck to cla1m your pr1ze"))            # False: false negative