# GROCERY BILLING SYSTEM

class Product:
    def __init__(self,pid,name,price,discount=0):
        self.pid=pid
        self.name=name
        self.price=price
        self.discount=discount

    def display(self):
        print(self.pid,"\t",self.name,"\tRs.",self.price,"\t",self.discount,"%")

class GroceryStore:
    def __init__(self):
        self.products={
            1:Product(1,"Rice",60,5),
            2:Product(2,"Sugar",45,0),
            3:Product(3,"Oil",150,10),
            4:Product(4,"Milk",30,0),
            5:Product(5,"Wheat",40,5),
            6:Product(6,"Soap",35,0),
            7:Product(7,"Candy",20,0)
        }
        self.bill_history=[]
        self.bill_id=1001

    def display_products(self):
        print("\n=========== AVAILABLE PRODUCTS ===========")
        print("ID\tProduct\tPrice\tDiscount")
        print("==========================================")
        for product in self.products.values():
            product.display()

    def add_product(self):
            pid=int(input("Enter Product ID: "))
            if pid in self.products:
                print("Product ID already exists!")
                return
            name=input("Enter Product Name: ")
            price=float(input("Enter Product Price: "))
            discount=float(input("Enter Discount Percentage: "))
            if price<=0 or discount<0 or discount>100:
                print("Invalid Price or Discount!")
                return
            self.products[pid]=Product(pid,name,price,discount)
            print("Product added successfully!")

    def update_price(self):
            pid=int(input("Enter Product ID: "))
            if pid not in self.products:
                print("Product Not Found!")
                return
            price=float(input("Enter New Price: "))
            if price<=0:
                print("Invalid Price!")
                return
            self.products[pid].price=price
            print("Price updated successfully!")

    def update_discount(self):
            pid=int(input("Enter Product ID: "))
            if pid not in self.products:
                print("Product Not Found!")
                return
            discount=float(input("Enter Discount Percentage: "))
            if discount<0 or discount>100:
                print("Discount must be between 0 and 100!")
                return
            self.products[pid].discount=discount
            print("Discount updated successfully!")

    def manage_products(self):
        while True:
            print("\n===== PRODUCT MANAGEMENT =====")
            print("1.Display Products")
            print("2.Add New Product")
            print("3.Update Product Price")
            print("4.Update Product Discount")
            print("5.Back to Main Menu")
            choice=input("Enter Your Choice: ")

            if choice=="1":
                self.display_products()
            elif choice=="2":
                self.add_product()
            elif choice=="3":
                self.update_price()
            elif choice=="4":
                self.update_discount()
            elif choice=="5":
                break
            else:
                print("Invalid Choice!")

    def generate_bill(self):
        name=input("Enter Customer Name: ")
        cart={}
        self.display_products()

        while True:
                pid=int(input("\nEnter Product ID(0 to finish): "))
                if pid==0:
                    break
                if pid not in self.products:
                    print("Invalid Product ID!")
                    continue
                quantity=int(input("Enter Quantity: "))
                if quantity<=0:
                    print("Enter valid quantity!")
                    continue
                cart[pid]=cart.get(pid,0)+quantity
                print("Product added to cart!")

        if not cart:
            print("Cart is Empty!")
            return

        subtotal=0
        total_discount=0
        print("\n========== GROCERY BILL ==========")
        print("Bill ID:",self.bill_id)
        print("Customer Name:",name)
        print("------------------------------------------")
        print("Product\tQty\tPrice\tDiscount\tAmount")

        for pid,quantity in cart.items():
            product=self.products[pid]
            amount=product.price*quantity
            discount_percent=product.discount

            if quantity>=10:
                discount_percent+=5

            discount_amount=amount*discount_percent/100
            final_amount=amount-discount_amount
            subtotal+=amount
            total_discount+=discount_amount

            print(product.name,quantity,product.price,
                  str(discount_percent)+"%",round(final_amount,2))

        total=subtotal-total_discount
        print("------------------------------------------")
        print("Subtotal: Rs.",round(subtotal,2))
        print("Total Discount: Rs.",round(total_discount,2))
        print("Final Amount: Rs.",round(total,2))
        print("==========================================")

        bill={"id":self.bill_id,"name":name,"total":total}
        self.bill_history.append(bill)
        self.bill_id+=1

    def view_bill_history(self):
        print("\n===== BILL HISTORY =====")
        if not self.bill_history:
            print("No Bills Available!")
            return
        for bill in self.bill_history:
            print("Bill ID:",bill["id"])
            print("Customer:",bill["name"])
            print("Total: Rs.",round(bill["total"],2))
            print("----------------------")

    def billing_menu(self):
        while True:
            print("\n===== BILLING SECTION =====")
            print("1.Generate New Bill")
            print("2.View Bill History")
            print("3.Back to Main Menu")
            choice=input("Enter Your Choice:")

            if choice=="1":
                self.generate_bill()
            elif choice=="2":
                self.view_bill_history()
            elif choice=="3":
                break
            else:
                print("Invalid Choice!")

class GroceryBilling:
    def __init__(self):
        self.store=GroceryStore()

    def menu(self):
        while True:
            print("\n===== GROCERY BILLING SYSTEM =====")
            print("1.Billing")
            print("2.Add/Update Products and Pricing")
            print("3.Exit")
            choice=input("Enter Your Choice:")

            if choice=="1":
                self.store.billing_menu()
            elif choice=="2":
                self.store.manage_products()
            elif choice=="3":
                print("Thank You for Shopping!")
                break
            else:
                print("Invalid Choice! Try Again.")

bill=GroceryBilling()
bill.menu()
