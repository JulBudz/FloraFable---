
import tkinter as tk
from tkinter import ttk, messagebox

from database.stock import get_stock_balance, get_stock_movements


class StockView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_stock()

    def create_interface(self):
        tk.Label(
            self.parent,
            text="Складские остатки",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        toolbar = tk.Frame(self.parent, bg="#F5F7F0")
        toolbar.pack(fill="x", pady=(0, 15))

        tk.Button(
            toolbar,
            text="Обновить остатки",
            command=self.load_stock,
            font=("Segoe UI", 10),
            bg="#426B50",
            fg="white",
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left")

        tk.Button(
            toolbar,
            text="История операций",
            command=self.show_movements,
            font=("Segoe UI", 10),
            bg="#718F76",
            fg="white",
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left", padx=10)

        table_frame = tk.Frame(self.parent, bg="#F5F7F0")
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "balance")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "name": "Название товара",
            "balance": "Остаток, шт."
        }

        widths = {
            "id": 70,
            "name": 300,
            "balance": 150
        }

        for column in columns:
            self.table.heading(column, text=headings[column])
            self.table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.count_label = tk.Label(
            self.parent,
            text="",
            font=("Segoe UI", 10),
            bg="#F5F7F0",
            fg="#718071"
        )
        self.count_label.pack(anchor="w", pady=10)

    def load_stock(self):
        try:
            stock = get_stock_balance()

            for item in self.table.get_children():
                self.table.delete(item)

            for row in stock:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        row.product_id,
                        row.product_name,
                        row.stock_balance
                    )
                )

            self.count_label.config(
                text=f"Всего товаров на складе: {len(stock)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить остатки:\n{error}"
            )

    def show_movements(self):
        try:
            movements = get_stock_movements()

            window = tk.Toplevel(self.parent)
            window.title("История складских операций")
            window.geometry("1100x500")     
            window.minsize(950, 400)
            window.configure(bg="#F5F7F0")

            tk.Label(
                window,
                text="История складских операций",
                font=("Segoe UI", 17, "bold"),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(anchor="w", padx=20, pady=15)

            columns = (
                "id",
                "product",
                "type",
                "quantity",
                "date",
                "reason"
            )

            table = ttk.Treeview(
                window,
                columns=columns,
                show="headings"
            )

            headings = {
                "id": "ID",
                "product": "ID товара",
                "type": "Операция",
                "quantity": "Количество",
                "date": "Дата",
                "reason": "Причина"
            }

            widths = {
                "id": 55,
                "product": 85,
                "type": 130,
                "quantity": 100,
                "date": 160,
                "reason": 350
            }

            for column in columns:
                table.heading(column, text=headings[column])
                table.column(
                    column,
                    width=widths[column],
                    minwidth=widths[column],
                    anchor="center",
                    stretch=(column == "reason")
    )

            for row in movements:
                movement_date = (
                    row.movement_date.strftime("%d.%m.%Y %H:%M")
                    if row.movement_date else ""
                )

                table.insert(
                    "",
                    "end",
                    values=(
                        row.movement_id,
                        row.product_id,
                        row.movement_type,
                        row.quantity,
                        movement_date,
                        row.reason or ""
                    )
                )

            table.pack(fill="both", expand=True, padx=20, pady=10)

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить историю операций:\n{error}"
            )
