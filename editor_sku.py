import json
import tkinter as tk
import os
import subprocess

BASE = os.path.dirname(__file__)
JSON_FILE = os.path.join(BASE, "data", "orderprepare_sku.json")

class Editor:
    def __init__(self, root):
        self.root = root
        self.root.title("SKU Order Editor (Prototype)")
        self.data = self.load()

        self.entries = {}

        row = 0
        for k, v in self.data.items():
            tk.Label(root, text=k).grid(row=row, column=0)
            e = tk.Entry(root, width=40)
            e.insert(0, str(v))
            e.grid(row=row, column=1)
            self.entries[k] = e
            row += 1

        tk.Button(root, text="Save", command=self.save).grid(row=row, column=0)
        tk.Button(root, text="Place Order", command=self.place).grid(row=row, column=1)

    def load(self):
        with open(JSON_FILE, "r") as f:
            return json.load(f)

    def save(self):
        for k in self.entries:
            self.data[k] = self.entries[k].get()

        with open(JSON_FILE, "w") as f:
            json.dump(self.data, f, indent=2)

        print("Saved SKU JSON")

    def place(self):
        self.save()
        subprocess.Popen(["python", os.path.join(BASE, "orderplace_stub.py")])
        self.root.destroy()

root = tk.Tk()
root.geometry("500x300")
app = Editor(root)
root.mainloop()