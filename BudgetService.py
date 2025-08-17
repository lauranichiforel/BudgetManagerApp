from datetime import datetime
from Connection import Connection
from plyer import notification

month = datetime.now().strftime("%m")
result = Connection.get_income(month)

if result and len(result) > 0 and result[0][0] is not None:
    income = result[0][0]
else:
    income = 0

data = Connection.get_budget()
if data and len(data) > 0:
    data = data[0]
else:
    data = ()

categories = {
    'Food and beverages': data[0] if len(data) > 0 else 0,
    'Housing': data[1] if len(data) > 1 else 0,
    'Transportation': data[2] if len(data) > 2 else 0,
    'Insurance': data[3] if len(data) > 3 else 0,
    'Utilities': data[4] if len(data) > 4 else 0,
    'Education': data[5] if len(data) > 5 else 0,
    'Healthcare': data[6] if len(data) > 6 else 0,
    'Vacations and recreation': data[7] if len(data) > 7 else 0,
    'Savings and investments': data[8] if len(data) > 8 else 0,
    'Debts': data[9] if len(data) > 9 else 0,
    'Clothing and personal care': data[10] if len(data) > 10 else 0,
    'Taxes and fees': data[11] if len(data) > 11 else 0,
    'Other expenses': data[12] if len(data) > 12 else 0
}


class BudgetService:

    @staticmethod
    def send_notification(title, message, duration):
        notification.notify(title=title, message=message, timeout=duration)

    @staticmethod
    def budget(month):
        cursor, conn = Connection.connection_to_db()
        query = "SELECT category, amount FROM expenses WHERE strftime('%m', date) = ?"
        cursor.execute(query, (month,))
        result = cursor.fetchall()
        conn.close()

        amount_in_categories = {}
        total_sum = 0
        exceeded_categories = {}

        for category, amount in result:
            amount_in_categories[category] = amount_in_categories.get(category, 0) + amount

        for category, limit in categories.items():
            if category in amount_in_categories:
                category_sum = amount_in_categories[category]
                total_sum += category_sum

                if limit > 0 and category_sum > limit:
                    exceeded_categories[category] = category_sum

        if total_sum > income:
            BudgetService.send_notification(
                "Budget exceeded",
                "Please note that you have exceeded your income for this month.",
                100
            )

        if exceeded_categories:
            message = "You have exceeded the budget for the following categories: "
            message += ", ".join([f"'{c}'" for c in exceeded_categories.keys()])
            message += ". Maybe you should check your expense history."

            BudgetService.send_notification(
                "Category budget exceeded",
                message,
                100
            )
