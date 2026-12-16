age=int(input("Enter your age: "))
if age>=18:
    print("You can vote")
    card=input("Voter card yes/no: ")
    if card.lower()=="yes":
        print("Vote now")
    elif card.lower()=="no":
        print("Get card first")
    else:
        print("Invalid")
else:
    print("Come back at 18")