import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id TEXT PRIMARY KEY,
    name TEXT,
    quantity TEXT,
    price TEXT
)
""")
conn.commit()

# ---------------- FUNCTIONS ----------------

def clear_entries():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


def add_product():
    product_id = id_entry.get()
    name = name_entry.get()
    quantity = quantity_entry.get()
    price = price_entry.get()

    if product_id == "" or name == "":
        messagebox.showwarning("Warning", "Please enter Product ID and Name")
        return

    try:
        cursor.execute(
            "INSERT INTO products VALUES (?, ?, ?, ?)",
            (product_id, name, quantity, price)
        )
        conn.commit()
        messagebox.showinfo("Success", "Product Added Successfully")
        clear_entries()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Product ID Already Exists")


def view_products():
    cursor.execute("SELECT * FROM products")
    records = cursor.fetchall()

    if not records:
        messagebox.showinfo("Inventory", "No Products Found")
        return

    result = ""

    for row in records:
        result += f"Product ID : {row[0]}\n"
        result += f"Name       : {row[1]}\n"
        result += f"Quantity   : {row[2]}\n"
        result += f"Price      : {row[3]}\n"
        result += "--------------------------\n"

    messagebox.showinfo("Products", result)


def update_product():
    product_id = id_entry.get()
    name = name_entry.get()
    quantity = quantity_entry.get()
    price = price_entry.get()

    cursor.execute(
        "UPDATE products SET name=?, quantity=?, price=? WHERE id=?",
        (name, quantity, price, product_id)
    )
    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Product Updated Successfully")
        clear_entries()
    else:
        messagebox.showerror("Error", "Product Not Found")


def delete_product():
    product_id = id_entry.get()

    cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Product Deleted Successfully")
        clear_entries()
    else:
        messagebox.showerror("Error", "Product Not Found")
        # ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Inventory Management System")
root.geometry("500x500")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="INVENTORY MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold"),
)
heading.pack(pady=10)

# Product ID
tk.Label(root, text="Product ID").pack()
id_entry = tk.Entry(root, width=30)
id_entry.pack(pady=5)

# Product Name
tk.Label(root, text="Product Name").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)

# Quantity
tk.Label(root, text="Quantity").pack()
quantity_entry = tk.Entry(root, width=30)
quantity_entry.pack(pady=5)

# Price
tk.Label(root, text="Price").pack()
price_entry = tk.Entry(root, width=30)
price_entry.pack(pady=5)

# Buttons
tk.Button(
    root,
    text="Add Product",
    width=20,
    bg="green",
    fg="white",
    command=add_product
).pack(pady=5)

tk.Button(
    root,
    text="View Products",
    width=20,
    bg="blue",
    fg="white",
    command=view_products
).pack(pady=5)

tk.Button(
    root,
    text="Update Product",
    width=20,
    bg="orange",
    fg="white",
    command=update_product
).pack(pady=5)

tk.Button(
    root,
    text="Delete Product",
    width=20,
    bg="red",
    fg="white",
    command=delete_product
).pack(pady=5)

root.mainloop()

# Close Database
conn.close()