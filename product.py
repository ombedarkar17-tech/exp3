print("Press 1 for Milk")
print("Press 2 for Bread")
print("Press 3 for Cookies")
print("Press 4 for Biscuits")
print("Press 5 for Eggs")
print("Press 6 for Soap")
print("Press 7 for Washing Powder")
print("Press 8 to exit and for your Total Bill")

product_price = {
    "milk": 40,
    "bread": 20,
    "cookies": 40,
    "biscuits": 20,
    "eggs": 30,
    "soap": 20,
    "washing_powder": 30
}

product_stock = {
    "milk": 20,
    "bread": 10,
    "cookies": 22,
    "biscuits": 5,
    "eggs": 7,
    "soap": 10,
    "washing_powder": 15
}

print("\nProduct price are=", product_price)
print("\nAvailable stocks for the products are =", product_stock)

total_bill = 0

while True:
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print("Milk is selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["milk"]:
            bill = no_packets * product_price["milk"]
            print("Bill for the milk is =", bill)
            product_stock["milk"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 2:
        print("Bread is selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["bread"]:
            bill = no_packets * product_price["bread"]
            print("Bill for the bread is =", bill)
            product_stock["bread"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 3:
        print("Cookies are selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["cookies"]:
            bill = no_packets * product_price["cookies"]
            print("Bill for the cookies is =", bill)
            product_stock["cookies"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 4:
        print("Biscuits are selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["biscuits"]:
            bill = no_packets * product_price["biscuits"]
            print("Bill for the biscuits is =", bill)
            product_stock["biscuits"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 5:
        print("Eggs are selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["eggs"]:
            bill = no_packets * product_price["eggs"]
            print("Bill for the eggs is =", bill)
            product_stock["eggs"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 6:
        print("Soap is selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["soap"]:
            bill = no_packets * product_price["soap"]
            print("Bill for the soap is =", bill)
            product_stock["soap"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 7:
        print("Washing Powder is selected")
        no_packets = int(input("Enter the number of packets to buy: "))
        if no_packets <= product_stock["washing_powder"]:
            bill = no_packets * product_price["washing_powder"]
            print("Bill for the washing powder is =", bill)
            product_stock["washing_powder"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient packets")

    elif choice == 8:
        print("Your Total Bill is =", total_bill)
        print("Thanks for your purchase! Enjoy your shopping :)")
        break

    else:
        print("Invalid choice. Please choose a valid option.")