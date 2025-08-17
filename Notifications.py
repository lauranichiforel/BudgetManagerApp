import sqlite3

def delete_all_expenses():
    # Conectarea la baza de date
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    # Executarea interogării SQL pentru ștergerea tuturor înregistrărilor din tabela "expenses"
    query = "DELETE FROM expenses"
    cursor.execute(query)

    # Confirmarea modificărilor și închiderea conexiunii la baza de date
    conn.commit()
    conn.close()

# Apelarea funcției pentru a șterge toate înregistrările din tabela "expenses"
delete_all_expenses()