from datetime import date
import sqlite3

# Conectați-vă la baza de date
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

# Generați o dată (luna curentă și anul curent)
current_date = date.today().replace(day=1)

# Definiți valorile pentru inserare
values = [current_date, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,1,1]

# Executați interogarea de inserare
query = "INSERT INTO budgets (date, income,food ,housing, transportation, insurance, utilities, education, healthcare, vacations_recreation, savings_investments, debts, clothing, taxes_fees, other_expenses, aux) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?,?)"
cursor.execute(query, values)

# Salvați schimbările și închideți conexiunea
conn.commit()
conn.close()