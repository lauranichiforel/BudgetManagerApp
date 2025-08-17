import tkinter as tk
from tkinter import messagebox

def afiseaza_notificare():
    messagebox.showinfo("Notificare", "Aceasta este o notificare!")
def afiseaza_eroare():
    messagebox.showerror("Eroare", "A apărut o eroare!")
# Creați fereastra principală
root = tk.Tk()

# Buton pentru afișarea notificării
buton_notificare = tk.Button(root, text="Afișează notificare", command=afiseaza_notificare)
buton_notificare.pack(pady=10)

# Buton pentru afișarea erorii
buton_eroare = tk.Button(root, text="Afișează eroare", command=afiseaza_eroare)
buton_eroare.pack(pady=10)

# Rulați bucla evenimentelor Tkinter
root.mainloop()