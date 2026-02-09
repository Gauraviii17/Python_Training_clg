print("1 = Square of side")
print("2 = Cube of side")
print("3 = Area of Circle")
print("4 = Area of Rectangle")

choice = int(input("Enter your choice: "))

def square(side):
    return side * side

def cube(cubeSide):
    return cubeSide * cubeSide * cubeSide

def area_of_circle(radius):
    return 3.14 * radius * radius

def area_of_rectangle(length, breadth):
    return length * breadth

if choice == 1:
    side = float(input("Enter side of square: "))
    a = square(side)
    print("Square:", a)

elif choice == 2:
    cubeSide = float(input("Enter side of cube: "))
    b = cube(cubeSide)
    print("Cube:", b)

elif choice == 3:
    radius = float(input("Enter radius of circle: "))
    c = area_of_circle(radius)
    print("Area of Circle:", c)

elif choice == 4:
    length = float(input("Enter length of rectangle: "))
    breadth = float(input("Enter breadth of rectangle: "))
    d = area_of_rectangle(length, breadth)
    print("Area of Rectangle:", d)

else:
    print("Invalid choice")
