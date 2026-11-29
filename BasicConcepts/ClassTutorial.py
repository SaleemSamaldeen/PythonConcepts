class Company:

    def __init__(self,revenue,expenses):
        self.revenue = revenue
        self.expenses = expenses

    def calculate_profit(self) -> float :
        return self.revenue - self.expenses

    def calculate_margin(self):
        profit = self.revenue - self.expenses
        margin = profit / self.revenue * 100
        return round(margin, 2)

companyApple = Company(300,200)

companyFlix = Company(500,100)

print(companyFlix.calculate_profit())
print(companyApple.calculate_margin())