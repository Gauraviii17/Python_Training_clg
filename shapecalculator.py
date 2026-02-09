shape=str(input("Enter the shape name: "))
if shape=="circle":
    radius=float(input("Enter the radius of the circle: "))
    area=3.14*radius*radius
    print("Area of the circle is:",area)
elif shape=="square":
    side=float(input("Enter the side length of the square: "))
    area=side*side
    print("Area of the square is:",area)
elif shape=="rectangle":
    length=float(input("Enter the length of the rectangle: "))
    breadth=float(input("Enter the breadth of the rectangle: "))
    area=length*breadth
    print("Area of the rectangle is:",area)
elif shape=="triangle":
    base=float(input("Enter the base length of the triangle: "))
    height=float(input("Enter the height of the triangle: "))
    area=0.5*base*height
    print("Area of the triangle is:",area)
elif shape=="pentagon":
    side=float(input("Enter the side length of the pentagon: "))
    area=(1/4)*(5*(5+(2*(5)**0.5))**0.5)*side*side
    print("Area of the pentagon is:",area)
elif shape=="hexagon":
    side=float(input("Enter the side length of the hexagon: "))
    area=(3*(3)**0.5/2)*side*side
    print("Area of the hexagon is:",area)
elif shape=="parallelogram":
    base=float(input("Enter the base length of the parallelogram: "))
    height=float(input("Enter the height of the parallelogram: "))
    area=base*height
    print("Area of the parallelogram is:",area)
elif shape=="trapezium":
    a=float(input("Enter the length of the first parallel side of the trapezium: "))
    b=float(input("Enter the length of the second parallel side of the trapezium: "))
    height=float(input("Enter the height of the trapezium: "))
    area=((a+b)/2)*height
    print("Area of the trapezium is:",area)
elif shape=="rhombus":
    d1=float(input("Enter the length of the first diagonal of the rhombus: "))
    d2=float(input("Enter the length of the second diagonal of the rhombus: "))
    area=(d1*d2)/2
    print("Area of the rhombus is:",area)
elif shape=="ellipse":
    a=float(input("Enter the length of the semi-major axis of the ellipse: "))
    b=float(input("Enter the length of the semi-minor axis of the ellipse: "))
    area=3.14*a*b
    print("Area of the ellipse is:",area)
elif shape=="cylinder":
    radius=float(input("Enter the radius of the cylinder: "))
    height=float(input("Enter the height of the cylinder: "))
    area=2*3.14*radius*height + 2*3.14*radius*radius
    print("Surface area of the cylinder is:",area)
elif shape=="sphere":
    radius=float(input("Enter the radius of the sphere: "))
    area=4*3.14*radius*radius
    print("Surface area of the sphere is:",area)
else:
    print("Shape not recognized")