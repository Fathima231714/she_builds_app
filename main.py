from tkinter import *
from tkinter import messagebox

# ----------------- COLORS -----------------
PRIMARY_COLOR = "#6a0dad"
BG_COLOR = "#f3e5f5"
BTN_COLOR = "#ce93d8"
TEXT_COLOR = "#4a148c"

APP_PIN = "1234"

# ----------------- DATA STORAGE -----------------
income_list = []
expense_list = []
skill_list = []

goal_name = ""
goal_target = 0

# ----------------- MAIN WINDOW -----------------
root = Tk()
root.title("SHE BUILDS")
root.geometry("800x600")
root.configure(bg=BG_COLOR)

# ================= HOME FRAME =================
home_frame = Frame(root, bg=BG_COLOR)
home_frame.pack(fill="both", expand=True)

Label(home_frame, text="SHE BUILDS",
      font=("Arial", 28, "bold"),
      bg=BG_COLOR,
      fg=PRIMARY_COLOR).pack(pady=20)

Label(home_frame,
      text="Earn. Learn. Rise.",
      font=("Arial", 16),
      bg=BG_COLOR).pack()

Label(home_frame,
      text="“Empowered women empower women.”",
      font=("Arial", 12, "italic"),
      bg=BG_COLOR,
      fg=TEXT_COLOR).pack(pady=15)

def open_finance():
    home_frame.pack_forget()
    pin_frame.pack(fill="both", expand=True)

def open_skill():
    home_frame.pack_forget()
    skill_frame.pack(fill="both", expand=True)

def open_dashboard():
    home_frame.pack_forget()
    dashboard_frame.pack(fill="both", expand=True)

Button(home_frame, text="📁 Private Finance",
       bg=BTN_COLOR,
       font=("Arial", 14, "bold"),
       width=30,
       relief="flat",
       command=open_finance).pack(pady=10)

Button(home_frame, text="🎓 Skill Swap",
       bg=BTN_COLOR,
       font=("Arial", 14, "bold"),
       width=30,
       relief="flat",
       command=open_skill).pack(pady=10)

Button(home_frame, text="📊 Growth Dashboard",
       bg=BTN_COLOR,
       font=("Arial", 14, "bold"),
       width=30,
       relief="flat",
       command=open_dashboard).pack(pady=10)

# ================= PIN FRAME =================
pin_frame = Frame(root, bg=BG_COLOR)

Label(pin_frame, text="Enter PIN to Access Private Finance",
      font=("Arial", 18, "bold"),
      bg=BG_COLOR,
      fg=TEXT_COLOR).pack(pady=40)

pin_entry = Entry(pin_frame, show="*", font=("Arial", 16))
pin_entry.pack(pady=10)

def check_pin():
    if pin_entry.get() == APP_PIN:
        pin_entry.delete(0, END)
        pin_frame.pack_forget()
        finance_frame.pack(fill="both", expand=True)
    else:
        messagebox.showerror("Error", "Wrong PIN")

Button(pin_frame, text="Unlock",
       bg=BTN_COLOR,
       font=("Arial", 14, "bold"),
       command=check_pin).pack(pady=10)

Button(pin_frame, text="Back",
       command=lambda: [pin_frame.pack_forget(),
                        home_frame.pack(fill="both", expand=True)]).pack()

# ================= FINANCE FRAME =================
finance_frame = Frame(root, bg=BG_COLOR)

Label(finance_frame, text="Finance Tracker",
      font=("Arial", 20, "bold"),
      bg=BG_COLOR,
      fg=PRIMARY_COLOR).pack(pady=15)

Label(finance_frame, text="Enter Amount", bg=BG_COLOR).pack()

amount_entry = Entry(finance_frame, font=("Arial", 14))
amount_entry.pack(pady=5)

def add_income():
    try:
        amount = int(amount_entry.get())
        income_list.append(amount)
        amount_entry.delete(0, END)
        messagebox.showinfo("Success", "Income Added")
    except:
        messagebox.showerror("Error", "Enter valid number")

def add_expense():
    try:
        amount = int(amount_entry.get())
        expense_list.append(amount)
        amount_entry.delete(0, END)
        messagebox.showinfo("Success", "Expense Added")
    except:
        messagebox.showerror("Error", "Enter valid number")

Button(finance_frame, text="Add Income",
       bg="#a5d6a7",
       width=25,
       command=add_income).pack(pady=5)

Button(finance_frame, text="Add Expense",
       bg="#ef9a9a",
       width=25,
       command=add_expense).pack(pady=5)

# ----------- SAVINGS GOAL -----------
Label(finance_frame, text="Set Savings Goal",
      font=("Arial", 14, "bold"),
      bg=BG_COLOR).pack(pady=10)

goal_entry = Entry(finance_frame)
goal_entry.pack()

target_entry = Entry(finance_frame)
target_entry.pack()

def set_goal():
    global goal_name, goal_target
    try:
        goal_name = goal_entry.get()
        goal_target = int(target_entry.get())
        messagebox.showinfo("Goal Set", "Savings Goal Added")
    except:
        messagebox.showerror("Error", "Enter valid target")

Button(finance_frame, text="Set Goal",
       bg=BTN_COLOR,
       width=25,
       command=set_goal).pack(pady=5)

Button(finance_frame, text="Back",
       command=lambda: [finance_frame.pack_forget(),
                        home_frame.pack(fill="both", expand=True)]).pack(pady=20)

# ================= SKILL FRAME =================
skill_frame = Frame(root, bg=BG_COLOR)

Label(skill_frame, text="Skill Swap",
      font=("Arial", 20, "bold"),
      bg=BG_COLOR,
      fg=PRIMARY_COLOR).pack(pady=15)

Label(skill_frame, text="Name", bg=BG_COLOR).pack()
name_entry = Entry(skill_frame)
name_entry.pack()

Label(skill_frame, text="Skill to Teach", bg=BG_COLOR).pack()
teach_entry = Entry(skill_frame)
teach_entry.pack()

Label(skill_frame, text="Skill to Learn", bg=BG_COLOR).pack()
learn_entry = Entry(skill_frame)
learn_entry.pack()

skill_listbox = Listbox(skill_frame, width=80, height=8)
skill_listbox.pack(pady=10)

def add_skill():
    profile = f"{name_entry.get()} | Teaches: {teach_entry.get()} | Wants: {learn_entry.get()}"
    skill_list.append(profile)
    skill_listbox.insert(END, profile)
    name_entry.delete(0, END)
    teach_entry.delete(0, END)
    learn_entry.delete(0, END)

Button(skill_frame, text="Add Skill",
       bg=BTN_COLOR,
       width=25,
       command=add_skill).pack(pady=5)

Button(skill_frame, text="Back",
       command=lambda: [skill_frame.pack_forget(),
                        home_frame.pack(fill="both", expand=True)]).pack(pady=10)

# ================= DASHBOARD FRAME =================
dashboard_frame = Frame(root, bg=BG_COLOR)

Label(dashboard_frame, text="Growth Dashboard",
      font=("Arial", 22, "bold"),
      bg=BG_COLOR,
      fg=PRIMARY_COLOR).pack(pady=20)

summary_label = Label(dashboard_frame,
                      text="",
                      font=("Arial", 15),
                      bg=BG_COLOR,
                      justify="left")
summary_label.pack(pady=20)

def refresh_dashboard():
    total_income = sum(income_list)
    total_expense = sum(expense_list)
    savings = total_income - total_expense

    if goal_target > 0:
        progress = (savings / goal_target) * 100
    else:
        progress = 0

    summary_label.config(
        text=f"Total Income: ₹{total_income}\n"
             f"Total Expense: ₹{total_expense}\n"
             f"Savings: ₹{savings}\n"
             f"Goal: {goal_name}\n"
             f"Progress: {progress:.2f}%\n"
             f"Skills Shared: {len(skill_list)}"
    )

Button(dashboard_frame, text="Refresh Dashboard",
       bg=BTN_COLOR,
       width=25,
       command=refresh_dashboard).pack(pady=5)

Button(dashboard_frame, text="Back",
       command=lambda: [dashboard_frame.pack_forget(),
                        home_frame.pack(fill="both", expand=True)]).pack(pady=10)

root.mainloop()