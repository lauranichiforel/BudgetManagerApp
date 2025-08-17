from datetime import *
import datetime as dt

import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.toast import ToastNotification
from ttkbootstrap.tableview import Tableview
from ttkbootstrap.validation import add_regex_validation

from matplotlib.figure import Figure

from BudgetService import BudgetService
from Connection import Connection

from ExpenseManager import ExpenseManager
from PieChart import PieChart
from BudgetCalculator import StivaCheltuieliGUI

class Expense_UI(ttk.Frame):
    def __init__(self, context):
        super().__init__(context, padding=(20, 10))
        self.pack(fill=BOTH, expand=YES)
        self.category = ttk.StringVar(value="")
        self.description = ttk.StringVar(value="")
        self.location = ttk.StringVar(value="")
        self.amount = ttk.DoubleVar()

        self.data = []
        self.colors = context.style.colors

        expense_text = "Please enter your expense: "
        expense = ttk.Label(self, text=expense_text, width=50)
        expense.pack(fill=X, pady=10)

        self.category = self.create_category(context)
        self.create_input("Description: ", self.description)
        self.create_input("Location: ", self.location)
        self.amount_entry = self.create_input("Amount: ", self.amount)
        self.date = self.create_date_entry()

        self.meter = self.create_meter(datetime.now().strftime('%m'))
        self.buttonbox()

        self.w = context.cget("background")
        figure = Figure(figsize=(3.2, 3.2), dpi=100, facecolor = context.cget("background"))

        self.pieChart = PieChart.create_pieChart(context, datetime.now().strftime('%m'), context.cget("background"))

        self.create_dropdown(self)

        self.table = self.create_table()

        self.expense_manager = ExpenseManager()

        self.bar = PieChart.create_bar_chart(self, context, context.cget("background"))
        self.win = context
        self.w_opened = False

    def create_input(self, label, variable):
        container = ttk.Frame(self)
        container.pack(fill=X, pady=5)

        label = ttk.Label(master=container, text=label, width=15)
        label.pack(side=LEFT, padx=12)

        input = ttk.Entry(master=container, textvariable=variable)
        input.pack(side=LEFT, padx=5, fill=X)

        add_regex_validation(input, r'^[a-zA-Z0-9_]*$')

        return input

    def create_date_entry(self):
        container = ttk.Frame(self)
        container.pack(fill=X, pady=5)

        label = ttk.Label(master=container, text="Date (Optional)", width=15)
        label.pack(side=LEFT, padx=12)

        dt = datetime.now()  # start date

        input = ttk.DateEntry(master=container, dateformat='%Y-%m-%d', firstweekday=2, startdate=dt)
        input.pack(side=LEFT, padx=5, fill=X)

        return input

    def create_category(self, context):
        option_var = tk.StringVar()
        option_var.set("Food & beverages")

        def update_selected_option():
            selected_option = option_var.get()
            input.configure(text=selected_option)
            self.category = option_var.get()

        container = ttk.Frame(self)
        container.pack(fill=X, pady=5)

        label = ttk.Label(master=container, text="Category", width=15)
        label.pack(side=LEFT, padx=12)

        input = ttk.Menubutton(master=container, text="Food & beverages", style='info.Outline.TMenubutton')
        input.pack(side=LEFT, padx=5, fill=X)

        menu = tk.Menu(input)
        input["menu"] = menu

        categories = {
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
            'Other expenses',
        }

        for option in categories:
            menu.add_radiobutton(label=option, value=option, variable=option_var, command=update_selected_option)

        return input

    def buttonbox(self):
        button_container = ttk.Frame(self)
        button_container.pack(fill=X, expand=YES, pady=(15, 10))

        cancel_button = ttk.Button(
            master=button_container,
            text="Cancel",
            command=self.on_cancel,
            bootstyle=DANGER,
            width=6,
        )

        cancel_button.pack(side=RIGHT, padx=5)

        submit_button = ttk.Button(
            master=button_container,
            text="Submit",
            command=self.on_submit,
            bootstyle=SUCCESS,
            width=6,
        )

        submit_button.pack(side=RIGHT, padx=5)

        new_window_btn = ttk.Button(
            master=button_container,
            text="Budget Planificator",
            command=self.open_window,
            bootstyle=INFO,
            width=18,
        )

        new_window_btn.pack(side=LEFT, padx= 5)

    def create_dropdown(self, context):
        option_var = tk.StringVar()
        option_var.set(datetime.now().strftime('%B'))
        months = self.calculate_month()

        month_mapping = {
            '01': 'January',
            '02': 'February',
            '03': 'March',
            '04': 'April',
            '05': 'May',
            '06': 'June',
            '07': 'July',
            '08': 'August',
            '09': 'September',
            '10': 'October',
            '11': 'November',
            '12': 'December'
        }

        def update_button_text():
            selected_option = option_var.get()
            menubtn.configure(text=selected_option)

            month = self.get_key_by_value(month_mapping, selected_option)

            self.pieChart.destroy()
            PieChart.create_pieChart(context, month, self.w)
            print(month)
            self.meter["amountused"] = Connection.get_amount_of_money_spent(month)

        menubtn = ttk.Menubutton(context, text=datetime.now().strftime('%B'), style='info.Outline.TMenubutton')

        menu = tk.Menu(menubtn)

        for option in months:
            menu.add_radiobutton(label=option, value=option, variable=option_var, command=update_button_text)

        menubtn['menu'] = menu
        menubtn.pack()

    def create_meter(self, month):
        meter = ttk.Meter(
            master=self,
            metersize=200,
            padding=7,
            amounttotal=10,
            amountused=Connection.get_amount_of_money_spent(month),
            metertype="full",
            subtext="Amount spent",
            interactive=False,
        )

        meter.pack()

        return meter


    def create_table(self):
        columns = [
            {"text": "Date", "stretch": True},
            {"text": "Category", "stretch": True},
            {"text": "Location", "stretch": True},
            {"text": "Description", "stretch": True},
            {"text": "Amount", "stretch": True},
        ]

        table = Tableview(
            master=self,
            coldata=columns,
            rowdata=self.data,
            paginated=True,
            searchable=True,
            bootstyle=PRIMARY,
        )

        table.pack(fill=BOTH, expand=YES, padx=10, pady=10)
        return table

    def on_submit(self):
        category = self.category
        description = self.description.get()
        location = self.location.get()
        amount = self.amount.get()
        date = self.date.entry.get()
        month = datetime.now().strftime("%m")

        added_succesfully = self.add_expense_in_database(date, amount, description, category, location)


        if added_succesfully is True:
            BudgetService.budget(month)

            toast = ToastNotification(
                title="Submission successful!",
                message="Your data has been successfully submitted.",
                duration=3000,
            )
            self.bar.destroy()
            PieChart.create_bar_chart(self, self.win, self.win.cget("background"))
        else:
            toast = ToastNotification(
                title="Submission failed!",
                message="Your data has not been successfully submitted.",
                duration=3000,
            )

        toast.show_toast()
        self.meter.configure(amountused=Connection.get_amount_of_money_spent(month))
        self.show_history()

    def on_cancel(self):
        self.quit()

    def open_window(self):
        if not self.w_opened:
            self.w_opened = True
            current_theme = ttk.Style().theme_use()
            new_window = ttk.Toplevel(self)
            ttk.Style().theme_use(current_theme)
            StivaCheltuieliGUI(new_window)

            def on_window_close():
                self.w_opened = False
                new_window.destroy()

            new_window.protocol("WM_DELETE_WINDOW", on_window_close)

    def calculate_month(self):
        months = []

        current_date = dt.date.today()

        current_month = current_date.month
        previous_month_1 = (current_month - 1) if current_month > 1 else 12
        previous_month_2 = (current_month - 2) if current_month > 2 else 12 + current_month - 2

        months.append(dt.date(1900, current_month, 1).strftime('%B'))
        months.append(dt.date(1900, previous_month_1, 1).strftime('%B'))
        months.append(dt.date(1900, previous_month_2, 1).strftime('%B'))

        return months
    def add_expense_in_database(self, date, amount, description, category, location):
        cursor, connection = Connection.connection_to_db()
        query = "INSERT INTO expenses (date, amount, description, category, location) VALUES (?, ?, ?, ?, ?)"
        cursor.execute(query, (date, amount, description, category, location))

        if cursor.rowcount > 0:
            connection.commit()
            connection.close()
            return True
        else:
            connection.close()
            return False

    def show_history(self):
        self.data.clear()
        list_of_expenses = Connection.get_history()
        for expense in list_of_expenses:
            self.data.append((expense.date, expense.category, expense.location, expense.description, expense.amount))

        self.table.destroy()
        self.table = self.create_table()

    def get_key_by_value(self, months, value):
        for key, val in months.items():
            if val == value:
                return key
        return None

if __name__ == "__main__":
    app = ttk.Window("Expense Manager", "cosmo", resizable=(False, False))
    app.geometry("1200x900")
    m = Expense_UI(app)
    m.show_history()
    app.mainloop()
