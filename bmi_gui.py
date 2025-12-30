import tkinter as tk
from tkinter import messagebox
from bmi_logic import calculate_bmi, bmi_category
from data_manager import save_record, read_all_records

from graphs import plot_bmi_trend

def calculate():
    try:
        name = entry_name.get()
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        result_label.config(text=f"BMI: {bmi} ({category})")
        save_data(name, weight, height, bmi, category)

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")

def show_history():
    name = entry_name.get()
    df = load_data(name)
    if df is not None and not df.empty:
        plot_bmi_trend(df)
    else:
        messagebox.showinfo("No Data", "No history found")

root = tk.Tk()
root.title("BMI Calculator")

tk.Label(root, text="Name").grid(row=0, column=0)
tk.Label(root, text="Weight (kg)").grid(row=1, column=0)
tk.Label(root, text="Height (m)").grid(row=2, column=0)

entry_name = tk.Entry(root)
entry_weight = tk.Entry(root)
entry_height = tk.Entry(root)

entry_name.grid(row=0, column=1)
entry_weight.grid(row=1, column=1)
entry_height.grid(row=2, column=1)

tk.Button(root, text="Calculate BMI", command=calculate).grid(row=3, column=0)
tk.Button(root, text="View History", command=show_history).grid(row=3, column=1)

result_label = tk.Label(root, text="")
result_label.grid(row=4, column=0, columnspan=2)

root.mainloop()