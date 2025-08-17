import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import date

from ttkbootstrap.toast import ToastNotification

from Connection import Connection

class NOD:
    def __init__(self, info):
        self.value = info
        self.next = None

class StivaCheltuieliGUI:
    def __init__(self, root):
        self.root = root
        self.coada = None
        self.stiva = None
        self.root.title("Budget Calculator")
        self.root.geometry("500x780")

        self.frame = ttk.Frame(self.root)
        self.frame.pack(pady=10)

        self.l_category = ttk.Label(self.frame, text="Category:")
        self.l_category.grid(row=0, column=0, padx=10, pady=5, sticky="e")

        self.menu_category = ttk.Menubutton(self.frame, text=" Select category ")
        self.menu_category.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        self.menu_category.menu = tk.Menu(self.menu_category, tearoff=0)
        self.menu_category["menu"] = self.menu_category.menu

        self.menu_category.menu.add_command(label="Food and beverages", command=lambda: self.select_category("Food and beverages"))
        self.menu_category.menu.add_command(label="Housing", command=lambda: self.select_category("Housing"))
        self.menu_category.menu.add_command(label="Transportation", command=lambda: self.select_category("Transportation"))
        self.menu_category.menu.add_command(label="Insurance", command=lambda: self.select_category("Insurance"))
        self.menu_category.menu.add_command(label="Utilities", command=lambda: self.select_category("Utilities"))
        self.menu_category.menu.add_command(label="Education", command=lambda: self.select_category("Education"))
        self.menu_category.menu.add_command(label="Healthcare", command=lambda: self.select_category("Healthcare"))
        self.menu_category.menu.add_command(label="Vacantions & recreation", command=lambda: self.select_category("Vacantions & recreation"))
        self.menu_category.menu.add_command(label="Savings and investments", command=lambda: self.select_category("Savings and investments"))
        self.menu_category.menu.add_command(label="Debts", command=lambda: self.select_category("Debts"))
        self.menu_category.menu.add_command(label="Clothing", command=lambda: self.select_category("Clothing"))
        self.menu_category.menu.add_command(label="Taxes and fees", command=lambda: self.select_category("Taxes and fees"))
        self.menu_category.menu.add_command(label="Other expenses", command=lambda: self.select_category("Other expenses"))


        self.l_percent = ttk.Label(self.frame, text="Percent:")
        self.l_percent.grid(row=1, column=0, padx=10, pady=5, sticky="e")

        self.percent = ttk.Entry(self.frame)
        self.percent.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        self.l_income = ttk.Label(self.frame, text="Venit:")
        self.l_income.grid(row=0, column=2, padx=10, pady=5, sticky="e")

        self.income = ttk.Entry(self.frame)
        self.income.grid(row=0, column=3, padx=10, pady=5, sticky="w")

        self.generate_budget_btn = ttk.Button(self.frame, text="Generate budget", command=self.generate_budget)
        self.generate_budget_btn.grid(row=1, column=3, columnspan=2, padx=20, pady=5, sticky="w")

        self.add_btn = ttk.Button(self.frame, text=" Add ", command=self.add_category)
        self.add_btn.grid(row=2, column=0, columnspan=2, padx=25, pady=5)

        self.delete_btn = ttk.Button(self.frame, text="Delete", command=self.delete_last_category)
        self.delete_btn.grid(row=2, column=1, columnspan=2, padx=25, pady=5)

        self.btn_transfera = ttk.Button(self.frame, text="Show", command=self.create_budget_dict)
        self.btn_transfera.grid(row=4, column=0, columnspan=2, padx=25, pady=5)

        self.btn_save = ttk.Button(self.frame, text="  Save ", command=self.save_custom_budget)
        self.btn_save.grid(row=4, column=1, columnspan=2, padx=25, pady=5)

        self.label_stiva = ttk.Label(self.root, text="Budget planned", font=('Arial', 14, 'bold'), background='#333333',
                                     foreground='white')
        self.label_stiva.pack()

        self.listbox_stiva = tk.Listbox(self.root, width=50, height=10, font=('Arial', 12), bg="#444444", fg="white")
        self.listbox_stiva.pack(pady=10)

        self.label_coada = ttk.Label(self.root, text="Budget saved:", font=('Arial', 14, 'bold'), background='#333333',
                                     foreground='white')
        self.label_coada.pack()

        self.listbox_coada = tk.Listbox(self.root, width=50, height=10, font=('Arial', 12), bg="#444444", fg="white")
        self.listbox_coada.pack(pady=10)

        self.categories = {
            'Food and beverages': 15,
            'Housing': 20,
            'Transportation': 10,
            'Insurance': 5,
            'Utilities': 5,
            'Education': 5,
            'Healthcare': 5,
            'Vacations and recreation': 5,
            'Savings and investments': 10,
            'Debts': 5,
            'Clothing and personal care': 5,
            'Taxes and fees': 5,
            'Other expenses': 5
        }

    def add_category(self):
        category = self.menu_category["text"]
        percent = self.percent.get()

        if category and percent:
            new_nod = NOD((category, percent))
            new_nod.next = self.stiva
            self.stiva = new_nod
            self.show_stack()
            self.menu_category["text"] = "Select category"
            self.percent.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Fields must be completed!")

    def delete_last_category(self):
        if self.stiva:
            self.stiva = self.stiva.next
            self.show_stack()
    def generate_budget(self):
        income = self.income.get()
        if income:
            generated_budget = {}
            for categorie, procent in self.categories.items():
                suma_categorie = float(income) * procent / 100
                generated_budget[categorie] = round(suma_categorie, 2)

            budget_text = "\n".join([f"{categorie}: {valoare}" for categorie, valoare in generated_budget.items()])

            budget = {
                'Food and beverages': 15,
                'Housing': 20,
                'Transportation': 10,
                'Insurance': 5,
                'Utilities': 5,
                'Education': 5,
                'Healthcare': 5,
                'Vacations and recreation': 5,
                'Savings and investments': 10,
                'Debts': 5,
                'Clothing and personal care': 5,
                'Taxes and fees': 5,
                'Other expenses': 5
            }

            messagebox.showinfo("Budget generated", budget_text)
            self.save_budget_in_db(budget)
        else:
            messagebox.showerror("Error", "Please insert the income value!")

        self.income.delete(0, tk.END)

    def show_stack(self):
        self.listbox_stiva.delete(0, tk.END)
        nod_curent = self.stiva
        while nod_curent:
            cheltuiala = nod_curent.value
            self.listbox_stiva.insert(tk.END, "- Category: {}, Percent: {}".format(cheltuiala[0], cheltuiala[1]))
            nod_curent = nod_curent.next

    def show_queue(self):
        self.listbox_coada.delete(0, tk.END)
        nod_curent = self.coada
        while nod_curent:
            cheltuiala = nod_curent.value
            self.listbox_coada.insert(tk.END, "- Category: {}, Percent: {}".format(cheltuiala[0], cheltuiala[1]))
            nod_curent = nod_curent.next

    def select_category(self, descriere):
        self.menu_category["text"] = descriere

    def get_data_from_stack(self):
        date_stiva = {}
        nod_curent = self.stiva
        while nod_curent:
            descriere = nod_curent.value[0]
            suma = nod_curent.value[1]
            date_stiva[descriere] = suma
            nod_curent = nod_curent.next
        return date_stiva

    def get_current_date(self):
        today = date.today()
        return today.strftime("%Y-%m-%d")

    def save_custom_budget(self):
        data = self.get_data_from_stack()
        self.save_budget_in_db(data)
    def save_budget_in_db(self, data):
        cursor, conn = Connection.connection_to_db()
        query = "UPDATE budgets SET date=?, income=?,food=?, housing=?, transportation=?, insurance=?, utilities=?, education=?, healthcare=?, vacations_recreation=?, savings_investments=?, debts=?, clothing=?, taxes_fees=?, other_expenses=? WHERE aux=1"

        values = [
            self.get_current_date(),
            self.income.get(),
            data.get('Food and beverages', 0),
            data.get('Housing', 0),
            data.get('Transportation', 0),
            data.get('Insurance', 0),
            data.get('Utilities', 0),
            data.get('Education', 0),
            data.get('Healthcare', 0),
            data.get('Vacations and recreation', 0),
            data.get('Savings and investments', 0),
            data.get('Debts', 0),
            data.get('Clothing and personal care', 0),
            data.get('Taxes and fees', 0),
            data.get('Other expenses', 0)
        ]

        cursor.execute(query, values)
        toast = ToastNotification(
            title="Budget saved!",
            message="Your budget has been successfully saved.",
            duration=3500,
        )
        conn.commit()
        conn.close()
        toast.show_toast()

    def create_budget_dict(self):
        data = Connection.get_budget()[0]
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
        self.add_categories_to_queue(budget)

    def add_categories_to_queue(self, categories):
        for category, percent in categories.items():
            new_nod = NOD((category, percent))
            if self.coada is None:
                self.coada = new_nod
            else:
                nod_tmp = self.coada
                while nod_tmp.next:
                    nod_tmp = nod_tmp.next
                nod_tmp.next = new_nod
        self.show_queue()


