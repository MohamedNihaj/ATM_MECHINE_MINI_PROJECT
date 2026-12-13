import json
import os
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime


# ============================================================
#                 NHJ BANK ATM SYSTEM
#                 PROFESSIONAL GUI VERSION
# ============================================================

DATA_FILE = "accounts.json"

accounts = {}
current_account = None

DAILY_WITHDRAWAL_LIMIT = 100000.00


# ============================================================
# COLORS
# ============================================================

NAVY = "#0F172A"
DARK_NAVY = "#111827"
TEAL = "#0F766E"
LIGHT_TEAL = "#14B8A6"

WHITE = "#FFFFFF"
BG = "#F1F5F9"
CARD = "#FFFFFF"

TEXT = "#1E293B"
MUTED = "#64748B"

GREEN = "#16A34A"
RED = "#DC2626"
BLUE = "#2563EB"
PURPLE = "#7C3AED"
ORANGE = "#EA580C"

BORDER = "#E2E8F0"


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("NHJ Bank ATM")
root.geometry("1050x700")
root.resizable(False, False)
root.configure(bg=BG)


# ============================================================
# ACCOUNT FUNCTIONS
# ============================================================

def create_default_accounts():

    global accounts

    accounts = {

        "10001": {
            "name": "Nihaj",
            "pin": "1234",
            "balance": 50000.00,
            "daily_withdrawn": 0.00,
            "last_withdraw_date": "",
            "history": []
        },

        "10002": {
            "name": "Manas",
            "pin": "5678",
            "balance": 30000.00,
            "daily_withdrawn": 0.00,
            "last_withdraw_date": "",
            "history": []
        },

        "10003": {
            "name": "Sobanujan",
            "pin": "2004",
            "balance": 100000.00,
            "daily_withdrawn": 0.00,
            "last_withdraw_date": "",
            "history": []
        },

        "10004": {
            "name": "A.Isham",
            "pin": "2008",
            "balance": 15000.00,
            "daily_withdrawn": 0.00,
            "last_withdraw_date": "",
            "history": []
        }
    }


def save_accounts():

    try:

        with open(DATA_FILE, "w") as file:

            json.dump(
                accounts,
                file,
                indent=4
            )

    except Exception as e:

        messagebox.showerror(
            "Save Error",
            f"Unable to save account data.\n\n{e}"
        )


def load_accounts():

    global accounts

    if os.path.exists(DATA_FILE):

        try:

            with open(DATA_FILE, "r") as file:

                accounts = json.load(file)

        except (json.JSONDecodeError, FileNotFoundError):

            create_default_accounts()

            save_accounts()

    else:

        create_default_accounts()

        save_accounts()


# ============================================================
# DATE / TIME
# ============================================================

def get_datetime():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def get_today():

    return datetime.now().strftime(
        "%Y-%m-%d"
    )


# ============================================================
# CLEAR SCREEN
# ============================================================

def clear_window():

    for widget in root.winfo_children():

        widget.destroy()


# ============================================================
# DAILY WITHDRAWAL RESET
# ============================================================

def reset_daily_withdrawal():

    if current_account is None:
        return

    account = accounts[current_account]

    today = get_today()

    if account.get("last_withdraw_date") != today:

        account["daily_withdrawn"] = 0.00

        account["last_withdraw_date"] = today

        save_accounts()


# ============================================================
# TRANSACTION
# ============================================================

def add_transaction(
        account_number,
        transaction_type,
        amount,
        balance
):

    transaction = (
        f"{get_datetime()} | "
        f"{transaction_type} | "
        f"Rs. {amount:,.2f} | "
        f"Balance: Rs. {balance:,.2f}"
    )

    accounts[account_number]["history"].append(
        transaction
    )


# ============================================================
# LOGIN SCREEN
# ============================================================

def login_screen():

    clear_window()

    main_frame = tk.Frame(
        root,
        bg=NAVY
    )

    main_frame.pack(
        fill="both",
        expand=True
    )

    # Login Card

    card = tk.Frame(
        main_frame,
        bg=WHITE,
        width=520,
        height=570
    )

    card.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    card.pack_propagate(False)

    # Logo

    logo = tk.Label(
        card,
        text="NHJ",
        font=("Arial", 28, "bold"),
        bg=TEAL,
        fg=WHITE,
        width=7,
        pady=8
    )

    logo.pack(
        pady=(35, 15)
    )

    # Title

    tk.Label(
        card,
        text="NHJ BANK",
        font=("Arial", 26, "bold"),
        bg=WHITE,
        fg=NAVY
    ).pack()

    tk.Label(
        card,
        text="SECURE ATM BANKING",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEAL
    ).pack(
        pady=(2, 35)
    )

    # Account Number

    tk.Label(
        card,
        text="ACCOUNT NUMBER",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=75
    )

    account_entry = tk.Entry(
        card,
        font=("Arial", 14),
        width=31,
        relief="solid",
        bd=1
    )

    account_entry.pack(
        pady=(7, 20),
        ipady=7
    )

    # PIN

    tk.Label(
        card,
        text="4-DIGIT PIN",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=75
    )

    pin_entry = tk.Entry(
        card,
        font=("Arial", 14),
        width=31,
        show="●",
        relief="solid",
        bd=1
    )

    pin_entry.pack(
        pady=(7, 25),
        ipady=7
    )

    attempts = [0]

    # ========================================================
    # LOGIN
    # ========================================================

    def login():

        global current_account

        account_number = account_entry.get().strip()
        pin = pin_entry.get().strip()

        if account_number == "":

            messagebox.showwarning(
                "Required",
                "Please enter your account number."
            )

            return

        if pin == "":

            messagebox.showwarning(
                "Required",
                "Please enter your PIN."
            )

            return

        if account_number not in accounts:

            messagebox.showerror(
                "Login Failed",
                "Account number not found."
            )

            return

        if pin == accounts[account_number]["pin"]:

            current_account = account_number

            attempts[0] = 0

            reset_daily_withdrawal()

            messagebox.showinfo(
                "Login Successful",
                f"Welcome to NHJ Bank,\n"
                f"{accounts[account_number]['name']}!"
            )

            dashboard()

        else:

            attempts[0] += 1

            remaining = 3 - attempts[0]

            pin_entry.delete(
                0,
                tk.END
            )

            if remaining > 0:

                messagebox.showerror(
                    "Incorrect PIN",
                    f"Incorrect PIN.\n\n"
                    f"{remaining} attempt(s) remaining."
                )

            else:

                messagebox.showerror(
                    "Account Locked",
                    "Too many incorrect PIN attempts.\n\n"
                    "Please try again."
                )

                account_entry.delete(
                    0,
                    tk.END
                )

                attempts[0] = 0

    # Login Button

    tk.Button(
        card,
        text="LOGIN SECURELY",
        font=("Arial", 11, "bold"),
        bg=TEAL,
        fg=WHITE,
        activebackground=DARK_NAVY,
        activeforeground=WHITE,
        width=30,
        height=2,
        bd=0,
        cursor="hand2",
        command=login
    ).pack()

    # Demo

    tk.Label(
        card,
        text="Demo: Account 10001  |  PIN 1234",
        font=("Arial", 9),
        bg=WHITE,
        fg=MUTED
    ).pack(
        pady=25
    )

    tk.Label(
        card,
        text="Your security is our priority",
        font=("Arial", 9),
        bg=WHITE,
        fg=MUTED
    ).pack()


# ============================================================
# DASHBOARD
# ============================================================

def dashboard():

    clear_window()

    account = accounts[current_account]

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        root,
        bg=NAVY,
        height=90
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="NHJ BANK",
        font=("Arial", 25, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(
        side="left",
        padx=35,
        pady=24
    )

    user_frame = tk.Frame(
        header,
        bg=NAVY
    )

    user_frame.pack(
        side="right",
        padx=35
    )

    tk.Label(
        user_frame,
        text="WELCOME",
        font=("Arial", 8, "bold"),
        bg=NAVY,
        fg=LIGHT_TEAL
    ).pack(
        anchor="e"
    )

    tk.Label(
        user_frame,
        text=account["name"],
        font=("Arial", 12, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(
        anchor="e"
    )

    # ========================================================
    # BALANCE CARD
    # ========================================================

    balance_frame = tk.Frame(
        root,
        bg=TEAL,
        height=135
    )

    balance_frame.pack(
        fill="x",
        padx=35,
        pady=22
    )

    tk.Label(
        balance_frame,
        text="AVAILABLE BALANCE",
        font=("Arial", 10, "bold"),
        bg=TEAL,
        fg=WHITE
    ).pack(
        pady=(20, 3)
    )

    balance_label = tk.Label(
        balance_frame,
        text=f"Rs. {account['balance']:,.2f}",
        font=("Arial", 29, "bold"),
        bg=TEAL,
        fg=WHITE
    )

    balance_label.pack()

    # ========================================================
    # UPDATE BALANCE
    # ========================================================

    def update_balance():

        balance_label.config(
            text=f"Rs. {account['balance']:,.2f}"
        )

    # ========================================================
    # BALANCE INQUIRY
    # ========================================================

    def check_balance():

        messagebox.showinfo(
            "Balance Inquiry",
            f"NHJ BANK\n\n"
            f"Account Holder : {account['name']}\n"
            f"Account Number : {current_account}\n\n"
            f"Available Balance:\n"
            f"Rs. {account['balance']:,.2f}"
        )

    # ========================================================
    # WITHDRAW
    # ========================================================

    def withdraw():

        reset_daily_withdrawal()

        amount = simpledialog.askfloat(
            "Cash Withdrawal",
            "Enter withdrawal amount (Rs.):",
            minvalue=1
        )

        if amount is None:
            return

        amount = round(amount, 2)

        if amount > account["balance"]:

            messagebox.showerror(
                "Insufficient Funds",
                f"Available balance:\n"
                f"Rs. {account['balance']:,.2f}"
            )

            return

        remaining_limit = (
            DAILY_WITHDRAWAL_LIMIT
            - account["daily_withdrawn"]
        )

        if amount > remaining_limit:

            messagebox.showerror(
                "Daily Limit Exceeded",
                f"Daily limit: "
                f"Rs. {DAILY_WITHDRAWAL_LIMIT:,.2f}\n\n"
                f"Remaining limit: "
                f"Rs. {remaining_limit:,.2f}"
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Withdrawal",
            f"Withdraw Rs. {amount:,.2f}?"
        )

        if not confirm:
            return

        account["balance"] -= amount

        account["daily_withdrawn"] += amount

        account["last_withdraw_date"] = get_today()

        add_transaction(
            current_account,
            "Cash Withdrawal",
            amount,
            account["balance"]
        )

        save_accounts()

        update_balance()

        messagebox.showinfo(
            "Withdrawal Successful",
            f"Please collect your cash.\n\n"
            f"Amount: Rs. {amount:,.2f}\n\n"
            f"Remaining Balance:\n"
            f"Rs. {account['balance']:,.2f}"
        )

    # ========================================================
    # DEPOSIT
    # ========================================================

    def deposit():

        amount = simpledialog.askfloat(
            "Cash Deposit",
            "Enter deposit amount (Rs.):",
            minvalue=1
        )

        if amount is None:
            return

        amount = round(amount, 2)

        confirm = messagebox.askyesno(
            "Confirm Deposit",
            f"Deposit Rs. {amount:,.2f}?"
        )

        if not confirm:
            return

        account["balance"] += amount

        add_transaction(
            current_account,
            "Cash Deposit",
            amount,
            account["balance"]
        )

        save_accounts()

        update_balance()

        messagebox.showinfo(
            "Deposit Successful",
            f"Deposit completed.\n\n"
            f"Amount: Rs. {amount:,.2f}\n\n"
            f"New Balance:\n"
            f"Rs. {account['balance']:,.2f}"
        )

    # ========================================================
    # MONEY TRANSFER
    # ========================================================

    def transfer_money():

        receiver = simpledialog.askstring(
            "Money Transfer",
            "Enter receiver account number:"
        )

        if receiver is None:
            return

        receiver = receiver.strip()

        if receiver == "":

            messagebox.showwarning(
                "Required",
                "Please enter receiver account number."
            )

            return

        if receiver not in accounts:

            messagebox.showerror(
                "Account Not Found",
                "Receiver account does not exist."
            )

            return

        if receiver == current_account:

            messagebox.showerror(
                "Invalid Transfer",
                "You cannot transfer money to your own account."
            )

            return

        receiver_account = accounts[receiver]

        amount = simpledialog.askfloat(
            "Money Transfer",
            f"Receiver: {receiver_account['name']}\n\n"
            f"Enter transfer amount (Rs.):",
            minvalue=1
        )

        if amount is None:
            return

        amount = round(amount, 2)

        if amount > account["balance"]:

            messagebox.showerror(
                "Insufficient Funds",
                f"Available balance:\n"
                f"Rs. {account['balance']:,.2f}"
            )

            return

        # ====================================================
        # CONFIRMATION
        # ====================================================

        confirm = messagebox.askyesno(
            "Confirm Transfer",
            f"TRANSFER DETAILS\n\n"
            f"From:\n"
            f"{account['name']}\n"
            f"Account: {current_account}\n\n"
            f"To:\n"
            f"{receiver_account['name']}\n"
            f"Account: {receiver}\n\n"
            f"Amount:\n"
            f"Rs. {amount:,.2f}\n\n"
            f"Do you want to continue?"
        )

        if not confirm:
            return

        # ====================================================
        # DOUBLE CLICK PROTECTION
        # ====================================================

        # Disable transfer button during processing
        transfer_btn.config(
            state="disabled"
        )

        try:

            # Sender

            account["balance"] -= amount

            # Receiver

            receiver_account["balance"] += amount

            # Sender history

            sender_transaction = (
                f"{get_datetime()} | "
                f"Transfer Sent | "
                f"To: {receiver} "
                f"({receiver_account['name']}) | "
                f"Rs. {amount:,.2f} | "
                f"Balance: Rs. "
                f"{account['balance']:,.2f}"
            )

            account["history"].append(
                sender_transaction
            )

            # Receiver history

            receiver_transaction = (
                f"{get_datetime()} | "
                f"Transfer Received | "
                f"From: {current_account} "
                f"({account['name']}) | "
                f"Rs. {amount:,.2f} | "
                f"Balance: Rs. "
                f"{receiver_account['balance']:,.2f}"
            )

            receiver_account["history"].append(
                receiver_transaction
            )

            # Save once

            save_accounts()

            # Update UI

            update_balance()

            messagebox.showinfo(
                "Transfer Successful",
                f"Money transferred successfully.\n\n"
                f"Receiver: {receiver_account['name']}\n"
                f"Account: {receiver}\n"
                f"Amount: Rs. {amount:,.2f}\n\n"
                f"Remaining Balance:\n"
                f"Rs. {account['balance']:,.2f}"
            )

        finally:

            # Enable again

            transfer_btn.config(
                state="normal"
            )

    # ========================================================
    # TRANSACTION HISTORY
    # ========================================================

    def transaction_history():

        window = tk.Toplevel(root)

        window.title(
            "NHJ Bank - Transaction History"
        )

        window.geometry(
            "850x550"
        )

        window.configure(
            bg=WHITE
        )

        tk.Label(
            window,
            text="TRANSACTION HISTORY",
            font=("Arial", 21, "bold"),
            bg=WHITE,
            fg=NAVY
        ).pack(
            pady=(25, 5)
        )

        tk.Label(
            window,
            text=f"{account['name']}  |  Account {current_account}",
            font=("Arial", 10),
            bg=WHITE,
            fg=MUTED
        ).pack(
            pady=(0, 15)
        )

        text = tk.Text(
            window,
            font=("Consolas", 10),
            width=100,
            height=24,
            bg="#F8FAFC",
            fg=TEXT,
            relief="solid",
            bd=1
        )

        text.pack(
            padx=25,
            pady=10
        )

        history = account["history"]

        if not history:

            text.insert(
                tk.END,
                "No transactions found."
            )

        else:

            for number, item in enumerate(
                    history,
                    start=1
            ):

                text.insert(
                    tk.END,
                    f"{number}. {item}\n\n"
                )

        text.config(
            state="disabled"
        )

    # ========================================================
    # MINI STATEMENT
    # ========================================================

    def mini_statement():

        window = tk.Toplevel(root)

        window.title(
            "NHJ Bank - Mini Statement"
        )

        window.geometry(
            "750x500"
        )

        window.configure(
            bg=WHITE
        )

        tk.Label(
            window,
            text="NHJ BANK",
            font=("Arial", 22, "bold"),
            bg=WHITE,
            fg=NAVY
        ).pack(
            pady=(25, 3)
        )

        tk.Label(
            window,
            text="MINI STATEMENT",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=TEAL
        ).pack(
            pady=(0, 20)
        )

        info = (
            f"Account Holder : {account['name']}\n"
            f"Account Number : {current_account}\n"
            f"Current Balance: Rs. "
            f"{account['balance']:,.2f}"
        )

        tk.Label(
            window,
            text=info,
            font=("Arial", 11),
            bg=WHITE,
            fg=TEXT,
            justify="left"
        ).pack(
            anchor="w",
            padx=45
        )

        text = tk.Text(
            window,
            width=85,
            height=15,
            font=("Consolas", 9),
            bg="#F8FAFC",
            fg=TEXT
        )

        text.pack(
            padx=25,
            pady=20
        )

        recent = account["history"][-5:]

        if not recent:

            text.insert(
                tk.END,
                "No recent transactions."
            )

        else:

            for item in recent:

                text.insert(
                    tk.END,
                    item + "\n\n"
                )

        text.config(
            state="disabled"
        )

    # ========================================================
    # CHANGE PIN
    # ========================================================

    def change_pin():

        old_pin = simpledialog.askstring(
            "Change PIN",
            "Enter current PIN:",
            show="*"
        )

        if old_pin is None:
            return

        if old_pin != account["pin"]:

            messagebox.showerror(
                "Error",
                "Incorrect current PIN."
            )

            return

        new_pin = simpledialog.askstring(
            "Change PIN",
            "Enter new 4-digit PIN:",
            show="*"
        )

        if new_pin is None:
            return

        if (
            len(new_pin) != 4
            or not new_pin.isdigit()
        ):

            messagebox.showerror(
                "Invalid PIN",
                "PIN must contain exactly 4 digits."
            )

            return

        if new_pin == old_pin:

            messagebox.showerror(
                "Invalid PIN",
                "New PIN must be different."
            )

            return

        confirm_pin = simpledialog.askstring(
            "Change PIN",
            "Confirm new PIN:",
            show="*"
        )

        if confirm_pin != new_pin:

            messagebox.showerror(
                "Error",
                "PIN confirmation does not match."
            )

            return

        account["pin"] = new_pin

        account["history"].append(
            f"{get_datetime()} | PIN Changed"
        )

        save_accounts()

        messagebox.showinfo(
            "Success",
            "PIN changed successfully."
        )

    # ========================================================
    # ACCOUNT INFORMATION
    # ========================================================

    def account_information():

        messagebox.showinfo(
            "Account Information",
            f"NHJ BANK\n\n"
            f"Account Holder:\n"
            f"{account['name']}\n\n"
            f"Account Number:\n"
            f"{current_account}\n\n"
            f"Available Balance:\n"
            f"Rs. {account['balance']:,.2f}"
        )

    # ========================================================
    # LOGOUT
    # ========================================================

    def logout():

        global current_account

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:

            current_account = None

            login_screen()

    # ========================================================
    # EXIT
    # ========================================================

    def exit_atm():

        confirm = messagebox.askyesno(
            "Exit ATM",
            "Are you sure you want to exit NHJ Bank?"
        )

        if confirm:

            root.destroy()

    # ========================================================
    # BUTTON AREA
    # ========================================================

    button_frame = tk.Frame(
        root,
        bg=BG
    )

    button_frame.pack(
        fill="both",
        expand=True,
        padx=35
    )

    # ========================================================
    # BUTTON CREATOR
    # ========================================================

    def create_button(
            text,
            command,
            row,
            column,
            color
    ):

        button = tk.Button(
            button_frame,
            text=text,
            font=("Arial", 10, "bold"),
            bg=color,
            fg=WHITE,
            activebackground=color,
            activeforeground=WHITE,
            width=24,
            height=2,
            bd=0,
            relief="flat",
            cursor="hand2",
            command=command
        )

        button.grid(
            row=row,
            column=column,
            padx=10,
            pady=7,
            sticky="ew"
        )

        return button

    # ========================================================
    # ATM BUTTONS
    # ========================================================

    create_button(
        "BALANCE INQUIRY",
        check_balance,
        0,
        0,
        BLUE
    )

    create_button(
        "CASH WITHDRAWAL",
        withdraw,
        0,
        1,
        RED
    )

    create_button(
        "CASH DEPOSIT",
        deposit,
        0,
        2,
        GREEN
    )

    # Transfer button stored globally inside dashboard scope
    transfer_btn = create_button(
        "TRANSFER MONEY",
        transfer_money,
        1,
        0,
        TEAL
    )

    create_button(
        "TRANSACTION HISTORY",
        transaction_history,
        1,
        1,
        PURPLE
    )

    create_button(
        "MINI STATEMENT",
        mini_statement,
        1,
        2,
        DARK_NAVY
    )

    create_button(
        "CHANGE PIN",
        change_pin,
        2,
        0,
        ORANGE
    )

    create_button(
        "ACCOUNT INFORMATION",
        account_information,
        2,
        1,
        BLUE
    )

    create_button(
        "LOGOUT",
        logout,
        2,
        2,
        NAVY
    )

    # ========================================================
    # EXIT
    # ========================================================

    tk.Button(
        root,
        text="EXIT ATM",
        font=("Arial", 10, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground="#991B1B",
        activeforeground=WHITE,
        width=18,
        height=1,
        bd=0,
        cursor="hand2",
        command=exit_atm
    ).pack(
        pady=(3, 15)
    )


# ============================================================
# MAIN
# ============================================================

def main():

    load_accounts()

    login_screen()

    root.mainloop()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    main()