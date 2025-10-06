import tkinter as tk
from tkinter import messagebox
import csv

class Slength:
    def __init__(self, sepal_length):
        self.sepal_length = sepal_length

class Swidth:
    def __init__(self, sepal_width):
        self.sepal_width = sepal_width

class Plength:
    def __init__(self, petal_length):
        self.petal_length = petal_length

class Pwidth:
    def __init__(self, petal_width):
        self.petal_width = petal_width

def zapisz_dane():
    sepal_length_val = entry_slength.get()
    sepal_width_val = entry_swidth.get()
    petal_length_val = entry_plength.get()
    petal_width_val = entry_pwidth.get()

    if not sepal_length_val or not sepal_width_val or not petal_length_val or not petal_width_val:
        messagebox.showerror("Błąd", "Wszystkie pola muszą być wypełnione!")
        return

    sepal_length = Slength(sepal_length_val)
    sepal_width = Swidth(sepal_width_val)
    petal_length = Plength(petal_length_val)
    petal_width = Pwidth(petal_width_val)

    with open("dane.csv", "w", newline="") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["sepal_length", "sepal_width", "petal_length", "petal_width"])
        writer.writerow([sepal_length.sepal_length, sepal_width.sepal_width, petal_length.petal_length, petal_width.petal_width])

    messagebox.showinfo("Dane zapisane", "Dane zostały zapisane pomyślnie!")

root = tk.Tk()
root.title("Rozbudowana aplikacja")
root.geometry("600x400")

font_style = ('Arial', 14)

label_slength = tk.Label(root, text="Sepal length:", font=font_style)
label_slength.grid(row=0, column=0, padx=10, pady=10, sticky="e")

entry_slength = tk.Entry(root, font=font_style)
entry_slength.grid(row=0, column=1, padx=10, pady=10)

label_swidth = tk.Label(root, text="Sepal width:", font=font_style)
label_swidth.grid(row=1, column=0, padx=10, pady=10, sticky="e")

entry_swidth = tk.Entry(root, font=font_style)
entry_swidth.grid(row=1, column=1, padx=10, pady=10)

label_plength = tk.Label(root, text="Petal length:", font=font_style)
label_plength.grid(row=2, column=0, padx=10, pady=10, sticky="e")

entry_plength = tk.Entry(root, font=font_style)
entry_plength.grid(row=2, column=1, padx=10, pady=10)

label_pwidth = tk.Label(root, text="Petal width:", font=font_style)
label_pwidth.grid(row=3, column=0, padx=10, pady=10, sticky="e")

entry_pwidth = tk.Entry(root, font=font_style)
entry_pwidth.grid(row=3, column=1, padx=10, pady=10)

btn_zapisz = tk.Button(root, text="Zapisz dane", font=font_style, command=zapisz_dane)
btn_zapisz.grid(row=4, column=0, columnspan=2, pady=20)

root.mainloop()
root.quit()

