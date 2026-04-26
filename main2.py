from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("300x300")
root.title("ATM MACHINE SIMULATION")

balance = 10000

# ----- Check Balance -----
def check_balance():
    messagebox.showinfo("Balance", f"Your current balance is: ₹{balance}")

# ----- Deposit -----
def balance_deposit():
    global balance
    amount = simple_input("Deposit Money", "Enter amount to deposit:")
    
    if amount is not None:
        balance += amount
        messagebox.showinfo("Success", f"₹{amount} deposited successfully!")

# ----- Withdraw -----
def balance_withdraw():
    global balance
    amount = simple_input("Withdraw Money", "Enter amount to withdraw:")
    
    if amount is not None:
        if amount > balance:
            messagebox.showerror("Error", "Insufficient balance!")
        else:
            balance -= amount
            messagebox.showinfo("Success", f"₹{amount} withdrawn successfully!")

# ----- Custom Input Dialog -----
def simple_input(title, prompt):
    top = Toplevel(root)
    top.title(title)
    top.geometry("300x120")

    value = []

    def submit():
        try:
            val = float(entry.get())
            if val <= 0:
                raise ValueError
            value.append(val)
            top.destroy()
        except:
            messagebox.showerror("Error", "Enter valid amount!")

    Label(top, text=prompt).pack(pady=10)
    entry = Entry(top)
    entry.pack(pady=5)

    Button(top, text="Submit", command=submit).pack(pady=10)

    root.wait_window(top)
    return value[0] if value else None


# ----- UI -----
Label(root, text="Welcome to ATM", font=("Arial", 18)).pack(pady=20)

Button(root, text="Check Balance", width=20, command=check_balance).pack(pady=5)
Button(root, text="Deposit Money", width=20, command=balance_deposit).pack(pady=5)
Button(root, text="Withdraw Money", width=20, command=balance_withdraw).pack(pady=5)
Button(root, text="Exit", width=20, command=root.destroy).pack(pady=20)

root.mainloop()