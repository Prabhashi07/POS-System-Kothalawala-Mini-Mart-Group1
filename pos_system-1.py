import tkinter as tk
from tkinter import messagebox

# 1. OOP Concept: Item Class to manage products
class Item:
    def __init__(self, name, price_per_unit, unit_type, stock):
        self.name = name
        self.price_per_unit = price_per_unit
        self.unit_type = unit_type
        self.stock = stock

    # Logic to check and reduce stock
    def update_stock(self, amount):
        if self.stock >= amount:
            self.stock -= amount
            return True
        return False

# 2. Inventory Initialization (Sugar and Rice removed)
inventory = {
    "Carrot": Item("Carrot", 400, "kg", 50),
    "Apple": Item("Apple", 150, "unit", 80),
    "Leeks": Item("Leeks", 320, "kg", 40),
    "Potato": Item("Potato", 280, "kg", 150),
    "Beans": Item("Beans", 450, "kg", 35),
    "Pumpkin": Item("Pumpkin", 180, "kg", 60),
    "Banana": Item("Banana", 200, "kg", 100),
    "Mango": Item("Mango", 120, "unit", 50),
    "Papaya": Item("Papaya", 250, "kg", 30),
    "Grapes": Item("Grapes", 900, "kg", 20)
}

# Variable to track the total revenue for the session
daily_total_sales = 0.0

# 3. Main GUI Window
root = tk.Tk()
root.title("Kothalawala Mini Mart - POS System")
root.geometry("450x600")
root.configure(bg="#f8f9fa")

# Function: Search for item details
def search_item():
    name = entry_item.get().capitalize()
    if name in inventory:
        item = inventory[name]
        lbl_result.config(
            text=f"Item: {item.name}\nPrice: Rs.{item.price_per_unit} per {item.unit_type}\nStock: {item.stock} {item.unit_type}", 
            fg="#2c3e50"
        )
    else:
        messagebox.showerror("Error", "Item not found in Inventory!")

# Function: Generate Bill and add to Daily Total
def generate_bill():
    global daily_total_sales
    name = entry_item.get().capitalize()
    try:
        qty = float(entry_qty.get())
        if name in inventory:
            item = inventory[name]
            if item.update_stock(qty):
                total = qty * item.price_per_unit
                daily_total_sales += total 
                messagebox.showinfo("Receipt", f"--- KDU Mini Mart ---\nItem: {name}\nQuantity: {qty}\nTotal Cost: Rs.{total:.2f}")
                lbl_result.config(text=f"Sale Successful! Remaining Stock: {item.stock}", fg="#27ae60")
            else:
                messagebox.showwarning("Stock Alert", "Insufficient stock available!")
        else:
            messagebox.showerror("Error", "Item not found!")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number for quantity!")

# Function: Show Daily Sales Summary
def show_summary():
    messagebox.showinfo("Daily Sales Summary", f"Total Revenue Generated Today:\nRs. {daily_total_sales:.2f}")

# --- UI Elements (Widgets) ---

tk.Label(root, text="Kothalawala Mini Mart", font=("Helvetica", 18, "bold"), bg="#f8f9fa", fg="#2c3e50").pack(pady=20)

tk.Label(root, text="Enter Item Name:", bg="#f8f9fa").pack()
entry_item = tk.Entry(root, font=("Arial", 12), justify="center")
entry_item.pack(pady=5)

tk.Label(root, text="Enter Quantity:", bg="#f8f9fa").pack()
entry_qty = tk.Entry(root, font=("Arial", 12), justify="center")
entry_qty.pack(pady=5)

# Styled Buttons
btn_search = tk.Button(root, text="Search Item", command=search_item, bg="#3498db", fg="white", width=25, font=("Arial", 10, "bold"))
btn_search.pack(pady=10)

btn_bill = tk.Button(root, text="Generate Bill", command=generate_bill, bg="#2ecc71", fg="white", width=25, font=("Arial", 10, "bold"))
btn_bill.pack(pady=10)

btn_summary = tk.Button(root, text="Show Daily Summary", command=show_summary, bg="#f39c12", fg="white", width=25, font=("Arial", 10, "bold"))
btn_summary.pack(pady=10)

# Result Label
lbl_result = tk.Label(root, text="", font=("Arial", 11), bg="#f8f9fa", justify="center")
lbl_result.pack(pady=30)

root.mainloop()