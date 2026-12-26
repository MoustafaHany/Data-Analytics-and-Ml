import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

# تحميل البيانات من ملف
def load_data():
    try:
        with open("accounts.json", "r") as f:
            return json.load(f)
    except:
        return {
            "1234": {"pin": "1111", "balance": 1000, "history": []}
        }

# حفظ البيانات
def save_data():
    with open("accounts.json", "w") as f:
        json.dump(accounts, f, indent=4)

accounts = load_data()
current_user = None

# تسجيل العمليات
def log_transaction(acc, text):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    accounts[acc]["history"].append(f"{text} | {time}")
    save_data()

# تسجيل الدخول
def login():
    global current_user
    acc = entry_acc.get()
    pin = entry_pin.get()

    if acc in accounts and accounts[acc]["pin"] == pin:
        current_user = acc
        frame_login.pack_forget()
        frame_menu.pack()
    else:
        messagebox.showerror("Error", "Wrong Account or PIN")

# عرض الرصيد
def check_balance():
    bal = accounts[current_user]["balance"]
    messagebox.showinfo("Balance", f"Your Balance: {bal} EGP")

# توزيع الفلوس (ATM denominations)
def calculate_cash(amount):
    notes = [200, 100, 50, 20, 10]
    result = {}
    for note in notes:
        count = amount // note
        if count > 0:
            result[note] = int(count)
            amount %= note
    return result

# سحب
def withdraw():
    try:
        amount = int(entry_amount.get())

        if amount % 10 != 0:
            messagebox.showerror("Error", "Amount must be multiple of 10")
            return

        if amount > accounts[current_user]["balance"]:
            messagebox.showerror("Error", "Insufficient Balance")
            return

        accounts[current_user]["balance"] -= amount
        cash = calculate_cash(amount)

        text = "Withdraw: " + str(amount)
        log_transaction(current_user, text)

        msg = "Take your cash:\n"
        for k, v in cash.items():
            msg += f"{k} EGP x {v}\n"

        messagebox.showinfo("Success", msg)
        save_data()

    except:
        messagebox.showerror("Error", "Invalid Input")

# إيداع
def deposit():
    try:
        amount = int(entry_amount.get())

        if amount <= 0:
            raise Exception

        accounts[current_user]["balance"] += amount
        log_transaction(current_user, f"Deposit: {amount}")
        save_data()

        messagebox.showinfo("Success", "Deposit Done")

    except:
        messagebox.showerror("Error", "Invalid Input")

# عرض العمليات
def show_history():
    history = accounts[current_user]["history"]
    text = "\n".join(history) if history else "No Transactions"
    messagebox.showinfo("History", text)

# خروج
def logout():
    global current_user
    current_user = None
    frame_menu.pack_forget()
    frame_login.pack()

# GUI
root = tk.Tk()
root.title("ATM Machine")
root.geometry("400x400")

# Login Frame
frame_login = tk.Frame(root)

tk.Label(frame_login, text="Account Number").pack()
entry_acc = tk.Entry(frame_login)
entry_acc.pack()

tk.Label(frame_login, text="PIN").pack()
entry_pin = tk.Entry(frame_login, show="*")
entry_pin.pack()

tk.Button(frame_login, text="Login", command=login).pack(pady=10)

frame_login.pack()

# Menu Frame
frame_menu = tk.Frame(root)

tk.Label(frame_menu, text="Enter Amount").pack()
entry_amount = tk.Entry(frame_menu)
entry_amount.pack()

tk.Button(frame_menu, text="Check Balance", command=check_balance).pack(pady=5)
tk.Button(frame_menu, text="Withdraw", command=withdraw).pack(pady=5)
tk.Button(frame_menu, text="Deposit", command=deposit).pack(pady=5)
tk.Button(frame_menu, text="History", command=show_history).pack(pady=5)
tk.Button(frame_menu, text="Logout", command=logout).pack(pady=5)

root.mainloop()