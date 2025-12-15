print("Hello, Welcome to AI Bot!")
name = input("Enter your name: ")
print("Nice to meet you", name)
print("How are yoy feeling today? good/bad ")
mood = input().lower()

if mood == "good":
    print("That´s great to hear, kepp up the positive vibes!")
elif mood == "bad":
    print("I´m sorry to hear that. Remember afterevery storm, comes a rainbow.")
else:
    print("I see, thanks for shring your feelings with me.")

print("It was nice talking to you", name ," have a nice wonderful day!")
