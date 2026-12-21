name = input("What's your name: ")

def greet(name):
    print("Hello \033[92m{}\033[0m! Welcome to AWS re/start".format(name))

greet(name)