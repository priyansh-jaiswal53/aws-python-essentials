userReply = input("Do you need to ship a package? (Enter yes or no)")
if userReply.lower() == "yes":
    print("We can help you ship the package")
    userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
    if userReply.lower() == "stamps":
        print("we have many stamp designs to choose from. ")
    elif userReply.lower() == "envelope":
        print("We have many envelope sizes to choose from. ")
    elif userReply.lower() == "copy":
        copies = input("How many copies do you want?\n *Enter a number*\n")
        print("Here are {} copies".format(copies))
    else:
        print("Thank you. come again!!")
else:
    print("come back when you want to ship, bitch!!")
