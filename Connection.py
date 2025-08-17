import json
import sqlite3
from datetime import datetime, timedelta

from Expense import Expense


class Connection:
    @staticmethod
    def history_of_expenses():
        connection = sqlite3.connect('expenses.db')
        cursor = connection.cursor()
        query = "SELECT * from expenses"
        cursor.execute(query)
        return cursor.fetchall()

    @staticmethod
    def connection_to_db():
        connection = sqlite3.connect('expenses.db')
        return connection.cursor(), connection

    @staticmethod
    def get_amount_of_money_spent(month):
       cursor, conn = Connection.connection_to_db()

       query = "SELECT amount FROM expenses WHERE strftime('%m', date) = ?"
       cursor.execute(query, (month,))
       amounts = [row[0] for row in cursor.fetchall()]
       conn.close()

       return sum(amounts)

    @staticmethod
    def get_info_for_pieChart(month):
        cursor, conn = Connection.connection_to_db()  # am folosit tuplu
        query = "SELECT amount, category FROM expenses WHERE strftime('%m', date) = ?"
        cursor.execute(query, (month,))
        info = cursor.fetchall()
        conn.close()
        return info

    @staticmethod
    def get_history():
        expenses = Connection.history_of_expenses()
        expenses_list = []

        for item in expenses:
            expense_date = item[1]
            expense_category = item[4]
            expense_location = item[5]
            expense_amount = item[2]
            expense_description = item[3]

            expense = Expense(expense_date, expense_amount, expense_description, expense_category, expense_location)
            expenses_list.append(expense)

        return expenses_list

    @staticmethod
    def get_last_three_months_amount():
        cursor, conn = Connection.connection_to_db()
        today = datetime.now()
        three_months_ago = today - timedelta(days=60)
        query = f"""
            SELECT amount, strftime('%Y-%m', date) as month
            FROM expenses
            WHERE date >= '{three_months_ago.strftime('%Y-%m-%d')}'
        """
        cursor.execute(query)
        info = cursor.fetchall()
        conn.close()
        return info

    @staticmethod
    def get_income(month):
        cursor, conn = Connection.connection_to_db()
        query = "SELECT income FROM budgets WHERE strftime('%m', date) = ?"
        cursor.execute(query, (month,))
        income = cursor.fetchall()
        conn.close()
        return income

    @staticmethod
    def get_budget():
        cursor, conn = Connection.connection_to_db()
        month = datetime.now().strftime("%m")
        query = "SELECT food, housing, transportation, insurance, utilities, education, healthcare, vacations_recreation, savings_investments, debts, clothing, taxes_fees, other_expenses FROM budgets WHERE strftime('%m', date) = ?"
        cursor.execute(query, (month,))
        data = cursor.fetchall()
        conn.close()
        return data
