import tkinter as tk
from tkinter import ttk, messagebox

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Order Management System")
        
        self.menu_items = {
            "Burger": 5.99,
            "Pizza": 8.99,
            "Salad": 4.99,
            "Soda": 1.99,
            "Coffee": 2.49,  
            "Tea": 1.49
        }
        self.exchange_rate = 0.85  # Example: USD to EUR 

        self.setup_background(root)
        
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.menu_labels = {}
        self.menu_quantities = {}
        row = 0

        # Menu items
        for item, price in self.menu_items.items():
            label = ttk.Label(frame, text=f"{item} (${price:.2f})")
            label.grid(row=row, column=0, padx=10, pady=5, sticky=tk.W)
            self.menu_labels[item] = label

            quantity_var = tk.IntVar(value=0)
            spinbox = ttk.Spinbox(frame, from_=0, to=20, textvariable=quantity_var, width=5)
            spinbox.grid(row=row, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_var
            row += 1   

        # Currency selection
        self.currency_var = tk.StringVar(value="USD")
        ttk.Label(frame, text="Currency:").grid(row=row, column=0, padx=10, pady=5, sticky=tk.W)
        currency_dropdown = ttk.Combobox(frame, textvariable=self.currency_var, values=["USD", "EUR"], state="readonly", width=10)
        currency_dropdown.grid(row=row, column=1, padx=10, pady=5)
        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_menu_prices)
        row += 1

        # Order button
        order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
        order_button.grid(row=row, column=0, columnspan=2, pady=10)

    def setup_background(self, root):
        try:
            bg_image = tk.PhotoImage(file="restaurant_bg.png")  # use PNG
            background_label = tk.Label(root, image=bg_image)
            background_label.image = bg_image  # keep reference
            background_label.place(relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading background image: {e}")

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "$" if currency == "USD" else "€"
        rate = 1 if currency == "USD" else self.exchange_rate
        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price:.2f})")

    def place_order(self):
        total = 0
        currency = self.currency_var.get()
        rate = 1 if currency == "USD" else self.exchange_rate
        symbol = "$" if currency == "USD" else "€"

        order_details = "Order Summary:\n"
        for item, quantity_var in self.menu_quantities.items():
            quantity = quantity_var.get()
            if quantity > 0:
                price = self.menu_items[item] * rate
                item_total = price * quantity
                total += item_total
                order_details += f"{item} x {quantity} = {symbol}{item_total:.2f}\n"

        if total > 0:
            order_details += f"\nTotal: {symbol}{total:.2f}"
            messagebox.showinfo("Order Placed", order_details)
            # Reset quantities
            for quantity_var in self.menu_quantities.values():
                quantity_var.set(0)
        else:
            messagebox.showwarning("No Items", "Please select at least one item to place an order.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.geometry("400x400")
    root.mainloop()
