menu = {
    "coffee":80000,
    "tea":50000,
    "cake":120000,
}
def show_menu():
    print("-------coffee Menu------")
    for product in menu:
        print(product,":", menu[product],"Toman")