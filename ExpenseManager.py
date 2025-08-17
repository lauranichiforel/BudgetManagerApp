class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.categories = {}

    def add_expense(self, expense):
        self.expenses.append(expense)
        category = expense.category
        if category not in self.categories:
            self.categories[category] = []
        self.categories[category].append(expense)

    def remove_expense(self, expense):
        if expense in self.expenses:
            self.expenses.remove(expense)
            category = expense.category
            if category in self.categories:
                self.categories[category].remove(expense)

    def get_expenses_by_category(self, category):
        if category in self.categories:
            return self.categories[category]
        return []
