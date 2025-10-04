import tkinter as tk
from tkinter import ttk, messagebox

PRODUCTS = [
    ("Daily Moisturizer", 12.99),
    ("Gentle Cleanser", 9.50),
    ("Lip Balm", 4.00),
]

def main():
    root = tk.Tk()
    root.title("Heres — The Product")
    root.geometry("420x300")
    root.resizable(False, False)

   
    listbox = tk.Listbox(root, height=8)
    for name, price in PRODUCTS:
        listbox.insert(tk.END, f"{name} — ${price:.2f}")
    listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10,4))

   
    detail_var = tk.StringVar(value="Select a product to see details")
    ttk.Label(root, textvariable=detail_var).pack(anchor=tk.W, padx=12)

    cart = []
    cart_var = tk.StringVar(value="Cart: 0 items")
    ttk.Label(root, textvariable=cart_var).pack(anchor=tk.E, padx=12, pady=(2,4))

    def on_select(event=None):
        sel = listbox.curselection()
        if not sel:
            return
        i = sel[0]
        name, price = PRODUCTS[i]
        detail_var.set(f"{name} — ${price:.2f}")

    def add_to_cart():
        sel = listbox.curselection()
        if not sel:
            messagebox.showinfo("Add to cart", "Please select a product first.")
            return
        i = sel[0]
        cart.append(PRODUCTS[i])
        cart_var.set(f"Cart: {len(cart)} items")
        messagebox.showinfo("Add to cart", f"Added {PRODUCTS[i][0]} to cart.")

    def checkout():
        if not cart:
            messagebox.showinfo("Checkout", "Your cart is empty.")
            return
        total = sum(p for (_, p) in cart)
        lines = "\n".join(f"{n} — ${p:.2f}" for (n, p) in cart)
        messagebox.showinfo("Checkout", f"Items:\n{lines}\n\nTotal: ${total:.2f}")
        cart.clear()
        cart_var.set("Cart: 0 items")

    
    btn_frame = ttk.Frame(root)
    btn_frame.pack(pady=6)
    ttk.Button(btn_frame, text="Add to Cart", command=add_to_cart).pack(side=tk.LEFT, padx=6)
    ttk.Button(btn_frame, text="Checkout", command=checkout).pack(side=tk.LEFT)

    listbox.bind("<<ListboxSelect>>", on_select)
    root.mainloop()

if __name__ == '__main__':
    main()
