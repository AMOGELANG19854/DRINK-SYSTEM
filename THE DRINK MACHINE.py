drinks = {
    'cola' : 14.00,
    'pepsi' : 12.00,
    'sprite': 17.00,
}
def menu():
    print('1.VIEW DRINKS')
    print('2. ORDER DRINK')
    print('3. view oder and drink') 
    print('4. EXIT')
    while True:
        option = input('ENTER UR OPTION2: ')
        
        if option == '1':
            view_drink()
        elif option == '2':
            order_drinks()
        elif option == '3':
            view_order()
        elif option == '4':
            break
        else:
            print('INVALID OPTION')
        
def view_drink():
    for key,value in drinks.items():
        print(key , value)
orders = []
order = []
def order_drinks():
    drink_name = input('ENTER DRINK NAME: ')
    if drink_name in drinks:
        orders.append(drink_name)
        order.append(drinks[drink_name])
        print('ORDER SUCCED')
    else:
        print('DRINKS NOT FOUND')
        
def view_order():
    l = 1
    for i in (orders):
        print(f'{l}.{i}')
        l += 1
    bill = sum(order)
    print(f'THE TOTAL BILL IS R{ bill}')
menu()
        
        