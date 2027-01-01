class Expense:
    def __init__(self, description, amount):
        self.description = description
        self.amount = amount

    def show(self):
        print(f"{self.description}: {self.amount}")



def add_expense(description, amount):
    with open("../expenses.txt", "a") as file:
        file.write(f"{description},{amount}\n")

#add_expense("coffee", 3.5)
#add_expense("bread", 2)
#add_expense("book",12.9)

def load_expenses():
    total = 0
    try:
        with open("../expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                amount = float(parts[1])
                total = total + amount
    except FileNotFoundError:
        pass
    return total



def ask_amount(question):
    while True:
        try:
            amount = float(input(question))
            return amount
        except ValueError:
            print("That was not a valid amount. Please try again.")


def load_all_expenses():
    expenses = []
    try:
        with open("../expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                amount = float(parts[1])
                expenses.append(Expense(parts[0], amount))
    except FileNotFoundError:
        pass
    return expenses



while True:
    try:
        print("1. add expense")
        print("2. Show total")
        print("3. Show all expenses")
        print("4. Quit")
        number = int(input("Choose a number: "))
        if number == 1:
            description = input("What product are you storing? ")
            amount = ask_amount("How much does the product cost? ")
            add_expense(description, amount)
            print("saved")
        elif number == 2:
            print(f"Total: {load_expenses()}")
        elif number == 3:
            for expense in load_all_expenses():
                expense.show()
        elif number == 4:
            print("Quitting...")
            break
        else:
            print("please choose a number 1, 2, 3 or 4")
    except ValueError:
        print("please choose a number 1, 2, 3 or 4")





