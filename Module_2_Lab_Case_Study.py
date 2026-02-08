# Name: [Harold Rogers]
# File Name: Module_2_Lab_Case_Study.py
# Description: Desktop app checks to see if a student has either made honor roll, 
# deans list, or didn't qualify for honors. Enter the studen't last name, first name, 
# and GPA as a float (for ex. 3.00) and click the 'Check Qualification' button to see 
# where they stand. Enter 'ZZZ' and click the 'Check Qualifications' button in the last 
# name field when you're ready to quit the app.

import tkinter as tk
from tkinter import messagebox

def check_honors():
    last_name = entry_last.get().strip()
    first_name = entry_first.get().strip()
    
    # Requirement: Quit if 'ZZZ'
    if last_name.upper() == 'ZZZ':
        root.destroy()
        return

    try:
        gpa = float(entry_gpa.get())
        
        # Logic from your Jupyter Notebook
        if gpa >= 3.5:
            msg = f"{first_name} {last_name} made the Dean's List!"
            color = "#27AE60" # Green from your Figma design
        elif gpa >= 3.25:
            msg = f"{first_name} {last_name} made the Honor Roll."
            color = "#2F80ED" # Blue from your Figma design
        else:
            msg = f"{first_name} {last_name} does not qualify for honors."
            color = "black"
            
        label_result.config(text=msg, fg=color)
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a numerical GPA (e.g. 3.8)")

# --- UI Setup (Matching your Figma Layout) ---
root = tk.Tk()
root.configure(bg="#534B4B")
root.title("Student Qualification Tracker")
root.geometry("400x400")
root.configure(padx=20, pady=20)

tk.Label(root, text="Student Last Name:").pack(pady=5)
entry_last = tk.Entry(root)
entry_last.pack(pady=5)

tk.Label(root, text="Student First Name:").pack(pady=5)
entry_first = tk.Entry(root)
entry_first.pack(pady=5)

tk.Label(root, text="GPA (Float):").pack(pady=5)
entry_gpa = tk.Entry(root)
entry_gpa.pack(pady=5)

btn_check = tk.Button(root, text="Check Qualification", command=check_honors, 
                      bg="#2F80ED", fg="white", font=("Arial", 10, "bold"))
btn_check.pack(pady=20)

label_result = tk.Label(root, text="", font=("Arial", 11, "italic"))
label_result.pack(pady=10)

root.mainloop()


