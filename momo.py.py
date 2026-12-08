import tkinter as tk
from tkinter import messagebox, simpledialog

# -------- Linked List --------
class Node:
    def __init__(self, text):
        self.text = text
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, text):
        n = Node(text)
        if not self.head:
            self.head = n
        else:
            p = self.head
            while p.next:
                p = p.next
            p.next = n

    def show(self):
        p, result = self.head, []
        while p:
            result.append(p.text)
            p = p.next
        return result


# -------- Airtel Money App --------
class AirtelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Airtel Money Demo")
        self.root.geometry("400x600")
        self.root.configure(bg="white")

        self.balance = 100000000000000
        self.password = "1234"
        self.transactions = LinkedList()

        self.login()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def title(self, text):
        tk.Label(self.root, text=text, font=("Arial", 22, "bold"),
                 fg="white", bg="#e60000", pady=15).pack(fill="x")

    def btn(self, text, command):
        tk.Button(self.root, text=text, command=command,
                  bg="#e60000", fg="white", font=("Arial", 11, "bold"),
                  width=25, pady=8).pack(pady=5)

    # -------- Login --------
    def login(self):
        self.clear()
        self.root.configure(bg="#e60000")

        tk.Label(self.root, text="AIRTEL MONEY",
                 font=("Arial", 28, "bold"),
                 fg="white", bg="#e60000").pack(pady=60)

        box = tk.Frame(self.root, bg="white", padx=30, pady=30)
        box.pack(padx=25)

        tk.Label(box, text="Phone Number", bg="white").pack()
        phone = tk.Entry(box)
        phone.pack(pady=8)

        tk.Label(box, text="Password", bg="white").pack()
        password = tk.Entry(box, show="*")
        password.pack(pady=8)

        def check():
            if phone.get() == "multi" and any.get() == self.password:
                self.home()
            else:
                messagebox.showerror("Error", "Wrong phone number or password")

        tk.Button(box, text="LOGIN", command=check,
                  bg="#e60000", fg="white", width=20, pady=8).pack(pady=15)

    # -------- Home --------
    def home(self):
        self.clear()
        self.root.configure(bg="white")
        self.title("AIRTEL MONEY")

        tk.Label(self.root, text=f"Balance: K {self.balance:.2f}",
                 font=("Arial", 20, "bold"), fg="#e60000",
                 bg="white").pack(pady=25)

        self.btn("Send Money", self.send)
        self.btn("Deposit Money", self.deposit)
        self.btn("View Balance", self.view_balance)
        self.btn("Transaction History", self.history)
        self.btn("Reverse Transaction", self.reverse)
        self.btn("Change Password", self.change_password)
        self.btn("Log Out", self.login)

    # -------- Functions --------
    def send(self):
        number = simpledialog.askstring("Send Money", "Recipient number:")
        amount = simpledialog.askfloat("Send Money", "Amount:")
        if number and amount:
            if amount <= self.balance:
                self.balance -= amount
                self.transactions.add(f"Sent K{amount:.2f} to {number}")
                messagebox.showinfo("Success", "Money sent successfully.")
                self.home()
            else:
                messagebox.showerror("Error", "Insufficient balance.")

    def deposit(self):
        amount = simpledialog.askfloat("Deposit", "Amount:")
        if amount and amount > 0:
            self.balance += amount
            self.transactions.add(f"Deposited K{amount:.2f}")
            messagebox.showinfo("Success", "Money deposited.")
            self.home()

    def view_balance(self):
        messagebox.showinfo("Balance", f"Your balance is K {self.balance:.2f}")

    def history(self):
        items = self.transactions.show()
        messagebox.showinfo("Transaction History",
                            "\n".join(items) if items else "No transactions.")

    def reverse(self):
        messagebox.showinfo(
            "Reverse Transaction",
            "In this short version, reversal is demonstrated through the "
            "transaction linked list."
        )

    def change_password(self):
        old = simpledialog.askstring("Password", "Current password:", show="*")
        if old == self.password:
            new = simpledialog.askstring("Password", "New password:", show="*")
            if new:
                self.password = new
                messagebox.showinfo("Success", "Password changed.")
        else:
            messagebox.showerror("Error", "Wrong password.")


root = tk.Tk()
AirtelApp(root)
root.mainloop()