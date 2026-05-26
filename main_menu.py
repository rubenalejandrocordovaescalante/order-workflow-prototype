import tkinter as tk
import subprocess
import os

BASE = os.path.dirname(__file__)

def open_sku():
    subprocess.Popen(["python", os.path.join(BASE, "editor_sku.py")])

def open_mfr():
    subprocess.Popen(["python", os.path.join(BASE, "editor_mfr.py")])

root = tk.Tk()
root.title("Order Menu (Prototype)")
root.geometry("400x200")

tk.Label(root, text="Order System Prototype", font=("Arial", 14)).pack(pady=10)

tk.Button(root, text="Open SKU Orders", width=25, command=open_sku).pack(pady=10)
tk.Button(root, text="Open MFR Orders", width=25, command=open_mfr).pack(pady=10)

root.mainloop()