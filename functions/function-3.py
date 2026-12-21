pi = 3.14159

def circle_area(r):
    return pi*r**2

r = input("radius of circle: ")
area = circle_area(int(r))

print(area)