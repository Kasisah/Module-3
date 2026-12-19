# Strings - Palindrome Check in Python (Without Built-in Functions)

text = "google"
reversed_text = text[::-1]

if text == reversed_text:
    print(text, "is a palindrome")
else:
    print(text, "is not a palindrome")
