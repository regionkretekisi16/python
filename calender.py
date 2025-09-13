import calendar 
import tkinter as tk
from tkinter import messagebox

def show_calendar():
    try:
        year = int(year_entry.get())
        cal = calendar.TextCalendar().formatyear(year, 2,1,1,3)
        text_area.config(state=tk.NORMAL)
        text_area.delete('1.0',tk. END)
        text_area.insert(tk.END,cal)
        text_area.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error","Masukkan tahun dalam formqat angka!")
        
        
root = tk.Tk()
root.title("Python Calendar")
root.geometry("500x600")

tk.Label(root, text= "Masukkan Tahun: ").pack(pady=5)
year_entry = tk.Entry(root)
year_entry.pack(pady=10)

tk.Button(root,text="Tampilkan kalender", command=show_calendar).pack(pady=5)

text_area = tk.Text(root, wrap=tk.WORD, width=5000, height=5000)
text_area.pack(pady=10)
text_area.config(state=tk.DISABLED)

root.mainloop()

                             