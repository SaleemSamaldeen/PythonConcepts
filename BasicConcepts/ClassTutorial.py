class Company:

    def __init__(self,revenue,expenses):
        self.revenue = revenue
        self.expenses = expenses

    def calculate_profit(self) -> float :
        return self.revenue - self.expenses

    def calculate_margin(self):
        try:
            profit = self.revenue - self.expenses
            margin = profit / self.revenue * 100
            return round(margin, 2)
        except ZeroDivisionError:
            print("Revenue is 0, can't calculate margin: ")


companyApple = Company(300,200)

companyFlix = Company(500,100)

companyDummy = Company(0,100)

print(companyFlix.calculate_profit())
print(companyApple.calculate_margin())
print(companyDummy.calculate_margin())