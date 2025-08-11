#custom coffee order system
def get_name():
    while True:
        name = input("Enter customer name :(type 'done' to finish) ").strip()
        if name:
            return name
def get_positive_integer(prompt): 
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.") 
def get_bool_from_user(prompt):
    true_set = {"true", "t", "yes", "y", "1"}
    false_set = {"false", "f", "no", "n", "0"} 
    while True:
         value = input(prompt).strip().lower()
         if value in true_set:
             return True
         elif value in false_set:
             return False
         else:
             print("Invalid input. Please enter 'true' or 'false'.")                 
orders = []
while True:
    name = get_name()
    if name.lower() == "done":
        break
    cups = get_positive_integer("Enter number of coffee cups needed: ")  
    milk = get_bool_from_user("Do you want milk? (true/false): ")  
    orders.append({"name": name, "cups": cups, "milk": milk})

print("\n--- Orders Summary ---")
for order in orders:
    cup_word = "coffee" if order["cups"] == 1 else "coffees"
    print(f"{order['name']} ordered {order['cups']} {cup_word} with milk: {order['milk']}")