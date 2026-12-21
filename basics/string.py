firstString = "thank"
secondString = "you"
blabla = firstString + secondString
print(blabla)

name = input("what's your name?\n")
color = input("what's your favorite color?\n")
animal = input("what's your favorite animal?\n")

print(name + " likes " + color + " " + animal)
print("{}, you like a {} {}!".format(name,color,animal))