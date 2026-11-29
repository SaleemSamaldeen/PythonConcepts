class FunctionConcepts:

    @staticmethod
    def get_username(f_name, l_name): #To have static method, declare with staticmethod annotation
        f_name = f_name.capitalize()
        l_name = l_name.capitalize()
        return f_name + " " + l_name

    @staticmethod
    def get_margin(revenue: float, expense : float) -> float:
        margin = revenue - expense / revenue * 100
        return margin

    @staticmethod
    def get_profit_margin(revenue: float, expense : float) -> float:
        profit = revenue - expense
        margin = revenue - expense / revenue * 100
        return profit,margin

    def get_total_expenses(self, *args):
        return sum(args)



function = FunctionConcepts() # to create an object for a class

calculation = function.get_profit_margin(50, 10)

print(f"Get profit and margin from function: ", calculation[0])

print(f'The user name is {function.get_username("John", "Smith")}')#calling method via object

print(f"The Username is via static method: ", function.get_username("python", "function")) #If static no need to use an object to call a method

print(f"Get only Margin from function: ", function.get_margin(revenue=50, expense=10))

print(f"Get both Profit and Margin from function: ", function.get_profit_margin(50, 10)) #returns tuples

print(f"To get total expenses: ", function.get_total_expenses(5,10,2))