# Name: [Harold Rogers]
# File Name: Module_2_Lab_Case_Study_change_1.py
# Description: Desktop app checks to see if a student has either made honor roll,
# deans list, or didn't qualify for honors. Enter the student's last name, first name,
# and GPA as a float (for ex. 3.90) and click the 'Add Student & Check' button to see
# where they stand. Enter 'ZZZ' and click the 'Add Student & Check' button in the last
# name field when you're ready to quit the app. As each student is entered, their names
# and rankings appear at the lower half of the app. The 1st rendering of the app didn’t
# include the list on the lower half. There was also a change of theme color of light blue/
# dark blue, which is more appealing.

import tkinter as tk
from tkinter import ttk, messagebox


def check_honors():
    last_name = entry_last.get().strip()
    first_name = entry_first.get().strip()

    # Quit/close app if 'ZZZ' is entered
    if last_name.upper() == 'ZZZ':
        root.destroy()
        return

    try:
        gpa = float(entry_gpa.get().strip())
        status = "No Honors"

        # Determine ranking based on thresholds
        if gpa >= 3.5:
            status = "Dean's List"
        elif gpa >= 3.25:
            status = "Honor Roll"

        # Insert the data into the visual list
        tree.insert("", tk.END, values=(first_name, last_name, f"{gpa:.2f}", status))

        # Reset inputs for the next student
        entry_first.delete(0, tk.END)
        entry_last.delete(0, tk.END)
        entry_gpa.delete(0, tk.END)
        entry_last.focus()

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a floating numerical GPA (e.g., 3.90)")


# --- UI Setup (Matching your Figma Layout) ---
root = tk.Tk()
root.title("Student Qualification Tracker")
root.geometry("600x550")
root.configure(bg="#BCD2E8")  # Light Blue background

# Table Styling (Treeview background)
style = ttk.Style()
style.theme_use("clam")  # 'clam' theme allows for background overrides
style.configure("Treeview",
                background="#BCD2E8",
                fieldbackground="#BCD2E8",
                foreground="#1E3F66",
                rowheight=25)
style.configure("Treeview.Heading", background="#528AAE", foreground="white", font=('Arial', 10, 'bold'))

# Input Area Frame
input_frame = tk.Frame(root, bg="#BCD2E8", padx=20, pady=20)
input_frame.pack()

# Input Labels (Dark Blue text on Light Blue background)
label_style = {"bg": "#BCD2E8", "fg": "#1E3F66", "font": ("Arial", 10, "bold")}

tk.Label(input_frame, text="Last Name:", **label_style).grid(row=0, column=0, sticky="w", pady=5)
entry_last = tk.Entry(input_frame, width=25)
entry_last.grid(row=0, column=1, padx=10)

tk.Label(input_frame, text="First Name:", **label_style).grid(row=1, column=0, sticky="w", pady=5)
entry_first = tk.Entry(input_frame, width=25)
entry_first.grid(row=1, column=1, padx=10)

tk.Label(input_frame, text="GPA (Float):", **label_style).grid(row=2, column=0, sticky="w", pady=5)
entry_gpa = tk.Entry(input_frame, width=25)
entry_gpa.grid(row=2, column=1, padx=10)

# Action Button (Dark Blue background with White text)
btn_add = tk.Button(input_frame, text="Add Student & Check", command=check_honors,
                    bg="#1E3F66", fg="white", font=("Arial", 10, "bold"), width=25)
btn_add.grid(row=3, columnspan=2, pady=20)

# List Area (Treeview)
tree_frame = tk.Frame(root, bg="#BCD2E8")
tree_frame.pack(fill="both", expand=True, padx=30, pady=10)

columns = ("first", "last", "gpa", "ranking")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)

tree.heading("first", text="First Name")
tree.heading("last", text="Last Name")
tree.heading("gpa", text="GPA")
tree.heading("ranking", text="Status")

tree.column("first", width=120)
tree.column("last", width=120)
tree.column("gpa", width=80, anchor="center")
tree.column("ranking", width=150, anchor="center")

tree.pack(fill="both", expand=True)

root.mainloop()
