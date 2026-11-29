# A dictionary stores data as key : value pairs
finance = {"revenue" : 50,
           "expense": 40
           }


# Read a value by its key: finance['revenue'] gives 50
# Single quotes are used for keys because the f-string itself uses double quotes
print(f"Current revenue: {finance['revenue']} and its expense: {finance['expense']}")

profit = finance['revenue'] - finance['expense']  # store the result in a normal variable
print(f"Profit of current year: {profit}")

# Assigning to a key that doesn't exist yet adds a new key : value pair
finance['profit'] = finance['revenue'] - finance['expense']
print(f"After adding profit: {finance}")  # {'revenue': 50, 'expense': 40, 'profit': 10}


# A list of dictionaries: each item in the list is one dictionary
financials = [
    {"revenue" : 50,"expense": 40 },
    {"revenue" : 100,"expense": 80},
    {"revenue" : 70,"expense": 50}
]

# fin is each dictionary in turn; adding 'profit' changes the dictionary inside the list
for fin in financials:
    fin['profit'] = fin['revenue'] - fin['expense']


print(f"After adding profit in financials: {financials}")


# A nested dictionary: each key (Q1, Q2, Q3) holds another dictionary as its value
finances = {
    "Q1": {"revenue" : 50,"expense": 40 },
    "Q2": {"revenue" : 100,"expense": 80},
    "Q3": {"revenue" : 70,"expense": 50},
}

# .items() gives each key : value pair, so quarter = "Q1" and data = {"revenue": 50, "expense": 40}
for quarter, data in finances.items():
    profit = data['revenue'] - data['expense'] # profit = revenue - expense (negative means a loss)
    margin = profit * 100 / data['revenue']  # profit as a percentage of revenue
    print(f"Margin {quarter}: {margin:.2f}")  # :.2f rounds the output to 2 decimal places
