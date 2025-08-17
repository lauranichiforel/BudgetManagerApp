import sqlite3

# Conectați-vă la baza de date
conn = sqlite3.connect('expenses.db')
c = conn.cursor()

# Executați comanda SQL pentru a șterge toate înregistrările din tabelul dorit
c.execute("DELETE FROM expenses")

# Salvați modificările și închideți conexiunea
conn.commit()
conn.close()