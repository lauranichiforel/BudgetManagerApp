from Connection import Connection

data  = Connection.get_budget()[0]

def create_budget_dict(data):
    categories = [
        'Food and beverages',
        'Housing',
        'Transportation',
        'Insurance',
        'Utilities',
        'Education',
        'Healthcare',
        'Vacations and recreation',
        'Savings and investments',
        'Debts',
        'Clothing and personal care',
        'Taxes and fees',
        'Other expenses'
    ]

    budget = dict(zip(categories, data))
    return budget

print(create_budget_dict(data))
income = Connection.get_income('07')[0][0]
print(income)

