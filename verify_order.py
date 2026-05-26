import json
import tkinter as tk
from tkinter import messagebox
import os
import subprocess

BASE = os.path.dirname(__file__)
JSON_FILE = os.path.join(BASE, "data", "orderprepare_sku.json")


class VerifyOrder:
    def __init__(self, root):
        self.root = root
        self.root.title("Order Verification (Prototype)")
        self.data = self.load()

        self.entries = {}
        row = 0

        tk.Label(
            root,
            text="ORDER SUBMITTED - VERIFY DETAILS",
            font=("Arial", 12),
            fg="green"
        ).grid(row=row, column=0, columnspan=2, pady=10)

        row += 1

        # Render JSON read-only
        for k, v in self.data.items():
            tk.Label(root, text=k).grid(row=row, column=0, sticky="w")

            e = tk.Entry(root, width=40)
            e.insert(0, str(v))
            e.config(state="disabled")  # IMPORTANT: read-only lock
            e.grid(row=row, column=1)

            self.entries[k] = e
            row += 1

        # Buttons
        tk.Button(
            root,
            text="CONFIRM POSTED",
            bg="green",
            command=self.confirm
        ).grid(row=row, column=0, pady=15)

        tk.Button(
            root,
            text="BACK TO MENU",
            command=self.back
        ).grid(row=row, column=1)

    def load(self):
        with open(JSON_FILE, "r") as f:
            return json.load(f)

    def confirm(self):
        messagebox.showinfo("Success", "Order marked as POSTED (prototype)")
        self.root.destroy()

        subprocess.Popen([
            "python",
            os.path.join(BASE, "main_menu.py")
        ])

    def back(self):
        self.root.destroy()
        subprocess.Popen([
            "python",
            os.path.join(BASE, "main_menu.py")
        ])


root = tk.Tk()
root.geometry("500x300")
app = VerifyOrder(root)
root.mainloop()