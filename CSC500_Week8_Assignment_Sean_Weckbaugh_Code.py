from datetime import datetime

#screenshots:
#invalid shopping date
#add an item, invalid price
#add an item, invalid quantity
#cart is empty message
#remove an item that does not exist in the cart
#add an item to the cart
#add an item that already exists in the cart
#update an item that does not exist in the cart
#update an item, invalid quantity
#update an item's quantity
#remove an item
#print out descriptions
#print out entire cart

#this is used to represent an item in the shopping cart
class ItemToPurchase:

    #default values are "none", 0.0, 0 and "none"
    def __init__(self, item_name: str="none", item_price: float=0.0, item_quantity: int=0, item_description: str="none"):
         self.__item_name = item_name
         self.__item_price = item_price
         self.__item_quantity = item_quantity
         self.__item_description = item_description
         return

    #getter for item name
    def get_name(self) -> str:
        return self.__item_name

    #getter for item price
    def get_price(self) -> float:
        return self.__item_price

    #getter for item quantity
    def get_quantity(self) -> int:
        return self.__item_quantity

    #getter for item description
    def get_description(self) -> str:
        return self.__item_description
    
    #this is used to return the cost of the item by quantity
    def get_subtotal_item_cost(self) -> float:
        return self.__item_price * self.__item_quantity

    #this is used to print the item cost
    def print_item_cost(self):
        print(self.__item_name, " ", str(self.__item_quantity), " @ ", f"${self.__item_price:.2f}", " = ", f"${self.get_subtotal_item_cost():.2f}")

#this is used to represent the customer's shopping cart
class ShoppingCart:

    #set initial values to "none, "January 1, 2020" and an empty cart
    def __init__(self, customer_name: str="none", current_date: str="January 1, 2020"):
         self.__customer_name = customer_name
         self.__current_date = current_date
         self.__cart_items: list[ItemToPurchase] = []
         return

    #getter for customer's name
    def get_customer_name(self) -> str:
        return self.__customer_name

    #getter for date of purchase
    def get_date_of_purchase(self) -> str:
        return self.__current_date

    #this is a helper function to locate the index of an item in the cart, or return -1 if the item doesn't exist in the cart
    def get_item_index(self, item_name: str) -> int:
    
        result = -1

        #loop through the cart and find the first matching item by name
        for i in range(len(self.__cart_items)):
            item = self.__cart_items[i]
            if (item.get_name().lower() == item_name.lower()):
                #set the index and exit the loop
                result = i
                break
    
        return result

    #this is a helper function to locate the index of an item in the cart, or return -1 if the item doesn't exist in the cart
    def get_item(self, item_name: str) -> ItemToPurchase | None:
        
        #loop through the cart and find the first matching item by name
        for i in range(len(self.__cart_items)):
            item = self.__cart_items[i]
            if (item.get_name().lower() == item_name.lower()):
                return item
        
        return None
        
    #this is used to add an item to the cart
    def add_item(self, cart_item: ItemToPurchase) -> None:
        
        #lookup the item
        item_index = self.get_item_index(cart_item.get_name())
        
        #only add the item if it doesn't already exist in the cart
        if (item_index == -1):
            self.__cart_items.append(cart_item)

    #this is used to remove an item from the cart
    def remove_item(self, item_name: str) -> None:

        #lookup the item
        item_index = self.get_item_index(item_name)

        #if the index is negative, it's not in the cart
        if (item_index == -1):
            print("Item not found in cart. Nothing removed.")
        #otherwise, remove the item from the cart
        else:
            del self.__cart_items[item_index]

    #this is used to update an item in the cart
    def modify_item(self, cart_item: ItemToPurchase) -> None:
        
        #lookup the item
        item_index = self.get_item_index(cart_item.get_name())

        #make sure the item exists in the cart
        if (item_index == -1):
            #print this message if nothing is found
            print("Item not found in cart. Nothing modified.")
            return
        
        #now modify the item's attributes
        item_name = cart_item.get_name()
        item_price = cart_item.get_price()
        item_quantity = cart_item.get_quantity()
        item_description = cart_item.get_description()
        item = ItemToPurchase(item_name, item_price, item_quantity, item_description)

        self.__cart_items[item_index] = item

    #this is used to get the total number of items in the cart
    def get_num_items_in_cart(self) -> int:
        
        result = 0

        #loop through the cart and add up the quantities
        for item in self.__cart_items:
            result += item.get_quantity()
        
        return result

    #this is used to get the total cost of the cart
    def get_cost_of_cart(self) -> float:

        result = 0.0

        #loop through the cart and add up the cost of each item
        for item in self.__cart_items:
            result += item.get_quantity() * item.get_price()
        
        return result

    #this is used to get the cart total
    def calculate_cart_total(self) -> float:

        result = 0

        #loop through the items and and add up the total, taking care of the quantity for each item
        for item in self.__cart_items:
            result += item.get_subtotal_item_cost()

        return result

    #this is used to display all the items in the cart
    def print_total(self) -> None:

        print("Name:", self.__customer_name)
        print("Date of purchase:", self.__current_date)
        
        #get the number of items in the cart
        num_items = self.get_num_items_in_cart()

        #if it's empty, print the message "SHOPPING CART IS EMPTY"
        if (num_items == 0):
            print("SHOPPING CART IS EMPTY")
            return
        
        #now display the results in dollars and cents
        print("TOTAL COST")
        total_cost = self.calculate_cart_total()
        for shopping_cart_item in self.__cart_items:
            shopping_cart_item.print_item_cost()
        print("Total:", f"${total_cost:.2f}")

    #this is used to display the description of every item in the cart
    def print_descriptions(self) -> None:
        
        print("Name:", self.__customer_name)
        print("Date of purchase:", self.__current_date)
        for item in self.__cart_items:
            print("Item name:", item.get_name())
            print("Item description:", item.get_description())

#this is used to get input from the user
def get_input():
    return input()

#this is used to validate input as a date
def validate_date(input_date):
    try:
        datetime.strptime(input_date, "%m/%d/%Y")
        return True
    except ValueError:
        return False

#this is used to validate the input as a float
def validate_float(input_number):
    try:
        result = float(input_number)
        return True
    except ValueError:
        return False

#this is used to validate the input as an integer
def validate_integer(input_number):
    try:
        result = int(input_number)
        return True
    except ValueError:
        return False

#this is used to get the shopping cart info
def get_shopping_cart() -> ShoppingCart:

    #first, get the customer's name
    print("Please enter your name:")
    customer_name = get_input()

    #now get the shopping cart date and validate the input
    print("Please enter the date of the purchase in MM/DD/YYYY format, with no time value:")
    current_date = get_input()
    if not validate_date(current_date):
        raise ValueError("Error. Shopping cart date must be a valid date value.")

    #now return the result as an instance of the newly created ShoppingCart class    
    result = ShoppingCart(customer_name, current_date)

    print("You entered:", result.get_customer_name(), ", ", result.get_date_of_purchase())

    return result

#this is for getting an item for the cart
def get_item_to_purchase() -> ItemToPurchase:

    #first, get the name of the item
    print("Please enter the item name:")
    item_name = get_input()

    #now, get the item description
    print("Please enter the item description:")
    item_description = get_input()
    
    #get the price and validate the input
    print("Please enter the item price:")
    item_price = get_input().replace("$", "")
    if not validate_float(item_price):
        raise ValueError("Error. Price of item must be a number.")
    item_price = float(item_price)

    #now get the quantity and validate the input
    print("Please enter the item quantity as an integer:")
    item_quantity = get_input()
    if not validate_integer(item_quantity):
        raise ValueError("Error. Quantity of item must be a integer.")
    item_quantity = int(item_quantity)

    #return the result as a list, as opposed to using separate variables
    result = ItemToPurchase(item_name, item_price, item_quantity, item_description)

    print("You entered: " + result.get_name() + ", " + result.get_description() + ", " + str(result.get_price()) + ", " + str(result.get_quantity()))

    return result

#this is used to return an item already in the cart
def get_item_from_cart(shopping_cart: ShoppingCart) -> ItemToPurchase:

    #prompt the user for the item name
    print("Enter the name of the item you'd like to retrieve.")
    response = get_input()

    #create a temporary placeholder to search for
    item_name = response.lower()

    #get the item index in the cart
    item = shopping_cart.get_item(item_name)

    #raise an error if the item is not found
    if (item is None):
        raise ValueError("Item by name " + response + " is not in the cart.")

    #now return a copy of the item in the cart
    item_name = item.get_name()
    item_price = item.get_price()
    item_quantity = item.get_quantity()
    item_description = item.get_description()
    result = ItemToPurchase(item_name, item_price, item_quantity, item_description)
    
    return result

#this is used to let the customer interact with the application via the console
def print_menu(shopping_cart: ShoppingCart):

    #put menu options in a dictionary
    menu_options = {"a": "Add item", "r": "Remove item", "c": "Change quantity", "i": "Output descriptions", "o": "Output shopping cart", "q": "Quit"}
    
    selected_option = ""
    error_message = ""

    #loop until user selects 'q'
    while(selected_option != 'q'):

        #prompt the user
        print("Please make a selection.")

        #print the menu
        for key in menu_options:
            print(key, ": ", menu_options[key])

        #get the user option
        selected_option = input().strip().lower()

        #prompt the user for an unkown option
        if not selected_option in menu_options:
            print("Option not recognized. Please try again.")
            continue
        
        try:
            #add an item as long as it does not exist in the cart
            if (selected_option == "a"):
                error_message = "Could not add item. Please try again."
                item_to_purchase = get_item_to_purchase()
                item_index = shopping_cart.get_item_index(item_to_purchase.get_name())
                if (item_index >= 0):
                    print("Item already exists in cart. Choose 'c' to change the quantity. Please try again.")
                else:
                    shopping_cart.add_item(item_to_purchase)
            #remove an item as long as it exists in the cart
            elif (selected_option == "r"):
                error_message = "Could not remove item. Please try again."
                item_to_remove = get_item_from_cart(shopping_cart)
                shopping_cart.remove_item(item_to_remove.get_name())
            #change an item's quantity as long as it exists in the cart
            elif (selected_option == "c"):
                error_message = "Could change quantity. Please try again."
                item_to_modify = get_item_from_cart(shopping_cart)
                #prompt the user if they want to change the item quantity
                print("Please enter the quantity as an integer value.")
                quantity = get_input().strip()
                if not validate_integer(quantity):
                    raise ValueError("Quantity must be an integer value.")
                #now, create the item and call the ShoppingCaart modify_item() method
                item_name = item_to_modify.get_name()
                item_price = item_to_modify.get_price()
                item_quantity = int(quantity)
                item_description = item_to_modify.get_description()
                item_to_modify = ItemToPurchase(item_name, item_price, item_quantity, item_description)
                shopping_cart.modify_item(item_to_modify)
            #print out cart descritptions
            elif (selected_option == "i"):
                error_message = "Could not output descriptions. Please try again."
                shopping_cart.print_descriptions()
            #print out the whole cart
            elif (selected_option == "o"):
                error_message = "Could not output cart. Please try again."
                shopping_cart.print_total()
            #the only other option in the dictionary is 'q', so we can assume the user entered 'q' and break out of the loop
            else:
                break
        except Exception as exc:
            print(exc)
            print(error_message)
    return

#main program routine
def main():

    try:
        #first, let's get the shopping cart info
        my_shopping_cart = get_shopping_cart()

        #now let's run the menu for the application
        print_menu(my_shopping_cart)
        
    except Exception as exc:
        print(exc)
        print("Please try again.")
        return

#unit test routine
def unit_tests():

    #first, let's test date inputs
    date_item = "10/22/2026"
    print(validate_date(date_item) == True)
    date_item = "test_date"
    print(validate_date(date_item) == False)

    #now, let's test floating value inputs
    float_item = 1.1
    print(validate_float(float_item) == True)
    float_item = "test_float"
    print(validate_float(float_item) == False)

    #now, let's test integer inputs
    int_item = 1
    print(validate_integer(int_item) == True)
    int_item = "test_int"
    print(validate_integer(int_item) == False)

    #initialize a shopping cart
    my_shopping_cart = ShoppingCart()

    #test default values
    print(my_shopping_cart.get_customer_name() == "none")
    print(my_shopping_cart.get_date_of_purchase() == "January 1, 2020")

    #set cart attributes
    my_shopping_cart = ShoppingCart("sean", "10/22/2026")
    print(my_shopping_cart.get_customer_name() == "sean")
    print(my_shopping_cart.get_date_of_purchase() == "10/22/2026")

    test_item = ItemToPurchase()

    #test default values
    print(test_item.get_name() == "none")
    print(test_item.get_price() == 0.0)
    print(test_item.get_quantity() == 0)
    print(test_item.get_description() == "none")

    #create some items for the cart
    first_item = ItemToPurchase("running shoes", 60.5, 2, "shoes")
    second_item = ItemToPurchase("shakespeare's collected works", 45.80, 1, "book")
    third_item = ItemToPurchase("ssd drive 500 mb", 100.20, 3, "electronics")

    #add the items for the cart
    my_shopping_cart.add_item(first_item)
    my_shopping_cart.add_item(second_item)
    my_shopping_cart.add_item(third_item)

    #test second item in cart
    cart_item = my_shopping_cart.get_item("shakespeare's collected works")
    if cart_item is not None:
        print(cart_item.get_name() == "shakespeare's collected works")
        print(cart_item.get_price() == 45.8)
        print(cart_item.get_quantity() == 1)
        print(cart_item.get_description() == "book")

    #remove an item
    my_shopping_cart.remove_item("shakespeare's collected works")

    #test the second item again
    cart_item = my_shopping_cart.get_item("shakespeare's collected works")
    print(cart_item == None)

    cart_item = my_shopping_cart.get_item("ssd drive 500 mb")
    if cart_item is not None:
        print(cart_item.get_name() == "ssd drive 500 mb")
        print(cart_item.get_price() == 100.20)
        print(cart_item.get_quantity() == 3)
        print(cart_item.get_description() == "electronics")

    #update the quantitiy
    first_item = ItemToPurchase(first_item.get_name(), first_item.get_price(), 3, first_item.get_description())
    my_shopping_cart.modify_item(first_item)

    #test the new quantity
    cart_item = my_shopping_cart.get_item("running shoes")
    if cart_item is not None:
        print(cart_item.get_quantity() == 3)

    #get the number of items in the cart
    num_items = my_shopping_cart.get_num_items_in_cart()

    #test the number of items in the cart
    print(num_items == 6)

    #get the cart cost
    cart_cost = my_shopping_cart.get_cost_of_cart()

    #test the cart cost
    print(cart_cost == ((60.5 * 3) + (100.2 * 3)))

#run the unit test
unit_tests()

#now run the program
if __name__ == "__main__":
    main()
