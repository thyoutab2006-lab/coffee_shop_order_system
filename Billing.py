from Order import orders
def calculate_total():
    total = 0
    for order in orders:
        price = order["price"]
        quantity = order["quantity"]
        total = total + (price * quantity)
        return total
def calculate_discount(total):
     if total > 1000000:
         discount = total * 0.10
     else:
         discount = 0
         return discount
def print_invoice():
     if len(orders) == 0 :
         print("No orders to print!")
     else:
         print("\n==========INVOICE==========")
         for order in orders:
             print("product:",order["name"])
             print("Quantity",order["quantity"])
             total = calculate_total()
             discount = calculate_discount(total)
             final_price = total - discount
             print("------------------------------")
             print("Total:",total,"Toman")
             print("Discount:",discount,"Toman")
             print("Final price :",final_price,"toman")
             print("=================================")