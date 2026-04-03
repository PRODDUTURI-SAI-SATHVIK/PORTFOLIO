MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 20
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 25
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 30
    }
}

resources = {
    "water": 3000,
    "milk": 2000,
    "coffee": 1000,
}
sum_1= 0
ask = "a"
def report():
    global sum_1
    print(resources["water"])
    print(resources["milk"])
    print(resources["coffee"])

def calculate_coins():
    global sum_1
    coin_rs_1 = int(input("enter how many 1 rupee coins you are paying:"))
    coin_rs_5 = int(input("enter how many 5 rupee coins you are paying:"))
    coin_rs_10 = int(input("enter how many 10 rupee coins you are paying:"))
    coin_rs_20 = int(input("enter how many 20 rupee coins you are paying:"))
    sum_1 = coin_rs_1*1 + coin_rs_5*5 + coin_rs_10*10 + coin_rs_20*20
    print(f"you have paid: {sum_1}rupees")
    return sum_1

def bill_checker(result):
    global ask
    global sum_1
    if int(MENU[ask]["cost"]) ==result:
        print("you have paid the correct amount")
        print("transaction succesful")
        return 1
    elif int(MENU[ask]["cost"]) <result:
        print("you have paid more than the cost")
        change = result - int(MENU[ask]["cost"])
        print(f"here is your change {change}")
        return 1
    else:
        print("money is insufficient")
        less_change = int(MENU[ask]["cost"])-result
        print(f"you are less by {less_change}")
        return 0

def resources_checker():
    global ask
    if int(resources["water"]) >= int(MENU[ask]["ingredients"]["water"]) and int(resources["milk"]) >=int(MENU[ask]["ingredients"][
        "milk"]) and int(resources["coffee"]) >= int(MENU[ask]["ingredients"]["coffee"]):
        return 1
    else:
        print("items are not sufficient")
        return 0

def update_resources():
    resources["water"] -= MENU[ask]["ingredients"]["water"]
    resources["milk"] -= MENU[ask]["ingredients"]["milk"]
    resources["coffee"] -= MENU[ask]["cost"]

def make_drink():
    drink=True
    while drink:
        global ask
        ask = input("What would you like to prefer?espresso/latte/cappuccino?").lower()
        global sum_1
        global result
        variable = resources_checker()
        if ask == "report":
            report()
        elif ask=="espresso":
            if variable==1:
                print("espresso costs 20 rupees")
                result = calculate_coins()
                variable_2 = bill_checker(result)
                if variable_2==1:
                    print(f"here is your order {ask}")
                    print("enjoy your drink")
                    update_resources()
                else:
                    print("sorry you don't have enough money")
            else:
                print("sorry we don't have enough resources")

        elif ask=="latte":
            if  variable == 1:
                print("latte costs 25 rupees")
                result = calculate_coins()
                variable_2 = bill_checker(result)
                if variable_2 == 1:
                    print(f"here is your order {ask}")
                    print("enjoy your drink")
                    update_resources()
                else:
                    print("sorry you don't have enough money")
            else:
                print("sorry we don't have enough resources")
        elif ask=="cappuccino":
            if  variable== 1:
                print("cappuccino costs 30 rupees")
                result = calculate_coins()
                variable_2 = bill_checker(result)
                if variable_2 == 1:
                    print(f"here is your order {ask}")
                    print("enjoy your drink")
                    update_resources()
                else:
                    print("sorry you don't have enough money")
            else:
                print("sorry we don't have enough resources")
        ask_1 = input("do you want any other drinks (yes/no)?").lower()
        if ask_1 == "yes":
            drink = True
        else:
            drink = False
make_drink()
