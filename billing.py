#product=["DL50","laptop",50000,"electronic","dell"]
#for i in range (len(product)):
#    print(product[i])

products=[
            {"pid":100,"category":"laptop","price":50000,"brand":"dell"},
            {"pid":200,"category":"mobile","price":14000,"brand":"samsung"},
            {"pid":300,"category":"laptop","price":60000,"brand":"asus"},
            {"pid":400,"category":"mobile","price":150000,"brand":"apple"},
            {"pid":500,"category":"mobile","price":12000,"brand":"redmi"},
            {"pid":600,"category":"laptop","price":40000,"brand":"lenovo"},
            {"pid":700,"category":"laptop","price":80000,"brand":"hp"},
            {"pid":800,"category":"mobile","price":10000,"brand":"oneplus"},
            {"pid":900,"category":"camera","price":20000,"brand":"sony"},
            {"pid":1000,"category":"camera","price":25000,"brand":"nikon"},
            {"pid":1100,"category":"tv","price":30000,"brand":"lg"},
            {"pid":1200,"category":"fridge","price":45000,"brand":"whirlpool"},
            {"pid":1300,"category":"tv","price":60000,"brand":"samsung"}
         ]

#initially empty
#initially empty
cart=[]
price=0
category=""     

while True:
    print("1.List all products")
    print("2.Buy Product")
    print("3.Get the Bill")
    print("0.Exit")

    userchoice=int(input("Enter your Choice: "))

    if userchoice==1:
        for pro in products:
            print(pro.get("category"),"-","-",pro.get("price"))

    elif userchoice==2:
        for pro in products:
            print(pro.get("pid"),"-",pro.get("category"))

        productID=int(input("Select Product Id to buy:"))
        productquntity=int(input("Enter Quantity:"))

        price = 0
        category = ""

        for pro in products:
            if pro.get("pid")==productID:
                price=pro.get("price")
                category=pro.get("category")
                break

        if price==0:
            print("Invalid Product ID!")
        else:
            total=price*productquntity
            p={"category":category,"price":price,"quantity":productquntity,"totalamt":total}
            cart.append(p)
            print("Product added to cart successfully!")

    elif userchoice==3:
        grandtotal=0
        for p in cart:
            print("|",p.get("category"),"|",p.get("price"),"|",p.get("quantity"),"|",p.get("totalamt"),"|")
            grandtotal=grandtotal+p.get("totalamt")

        print("Grand Total Amount is:",grandtotal,"Rs./-")

    else:
        print("Thank You !.....Visit Again...!")
        exit()
