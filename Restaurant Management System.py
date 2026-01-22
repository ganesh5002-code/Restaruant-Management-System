import tkinter as tk
from tkinter import ttk, messagebox


class Restaurant_Management_System:

    def __init__(self, window):
        self.window = window
        self.window.title("Restaurant Management System")

        # Menu prices in USD
        self.menu_items = {
            "Burger": 6,
            "Cake": 7,
            "Pizza": 6,
            "Soft Drink": 3,
            "Pasta": 5,
            "Milkshake": 4
        }

        self.exchange_rate = 82  # USD → INR

        self.setup_background()

        frame = ttk.Frame(window)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant Management System",
            font=("Arial", 20, "bold")
        ).grid(row=0, columnspan=3, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(frame, text=f"{item} ($ {price})", font=("Arial", 12))
            label.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            entry = ttk.Entry(frame, width=5)
            entry.grid(row=i, column=1, padx=10)
            self.menu_quantities[item] = entry

        self.currency_var = tk.StringVar(value="USD")
        ttk.Label(frame, text="Currency:", font=("Arial", 12)).grid(
            row=len(self.menu_items) + 1, column=0, pady=5
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            values=("USD", "INR"),
            state="readonly",
            width=10
        )
        currency_dropdown.grid(row=len(self.menu_items) + 1, column=1)
        self.currency_var.trace("w", self.update_menu_prices)

        ttk.Button(
            frame,
            text="Place Order",
            command=self.place_order
        ).grid(row=len(self.menu_items) + 2, columnspan=3, pady=10)

    def setup_background(self):
        canvas = tk.Canvas(self.window, width=800, height=600)
        canvas.place(x=0, y=0)

        try:
            bg = tk.PhotoImage(file="background.png")
            canvas.create_image(0, 0, anchor=tk.NW, image=bg)
            canvas.image = bg
        except:
            pass

    def update_menu_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} ({symbol}{price})")

    def place_order(self):
        total = 0
        currency = self.currency_var.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        summary = "Order Summary:\n\n"

        for item, entry in self.menu_quantities.items():
            qty = entry.get()
            if qty.isdigit() and int(qty) > 0:
                qty = int(qty)
                price = self.menu_items[item] * rate
                cost = qty * price
                total += cost
                summary += f"{item}: {qty} x {symbol}{price} = {symbol}{cost}\n"

        if total > 0:
            summary += f"\nTotal Cost: {symbol}{total}"
            messagebox.showinfo("Order Placed", summary)
        else:
            messagebox.showerror("Error", "Please order at least one item.")


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")
    app = Restaurant_Management_System(root)
    root.mainloop()
        




        