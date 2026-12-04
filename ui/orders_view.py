
import tkinter as tk
from tkinter import ttk, messagebox

from database.orders import (
    get_all_orders,
    get_order_items,
    start_order_processing,
    complete_order
)

from ui.order_create_view import OrderCreateView


class OrdersView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_orders()

    def create_interface(self):

        tk.Label(
            self.parent,
            text="Заказы",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        toolbar = tk.Frame(
            self.parent,
            bg="#F5F7F0"
        )
        toolbar.pack(fill="x", pady=(0, 15))

        buttons = [
            ("Обновить данные", self.load_orders, "#426B50"),
            ("+ Создать заказ", self.open_create_order, "#718F76"),
            ("Состав заказа", self.show_order_items, "#718F76"),
            ("В обработку", self.process_order, "#718F76"),
            ("Завершить заказ", self.finish_order, "#304A37")
        ]

        for text, command, color in buttons:
            tk.Button(
                toolbar,
                text=text,
                command=command,
                font=("Segoe UI", 10),
                bg=color,
                fg="white",
                relief="flat",
                padx=12,
                pady=8,
                cursor="hand2"
            ).pack(side="left", padx=(0, 8))

        table_frame = tk.Frame(
            self.parent,
            bg="#F5F7F0"
        )
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "client", "date", "status")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "№ заказа",
            "client": "Клиент",
            "date": "Дата заказа",
            "status": "Статус"
        }

        widths = {
            "id": 90,
            "client": 220,
            "date": 200,
            "status": 160
        }

        for column in columns:
            self.table.heading(
                column,
                text=headings[column]
            )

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

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.count_label = tk.Label(
            self.parent,
            text="",
            font=("Segoe UI", 10),
            bg="#F5F7F0",
            fg="#718071"
        )

        self.count_label.pack(
            anchor="w",
            pady=10
        )

    def load_orders(self):

        try:
            orders = get_all_orders()

            for item in self.table.get_children():
                self.table.delete(item)

            for order in orders:

                order_date = order.order_date.strftime(
                    "%d.%m.%Y %H:%M"
                )

                self.table.insert(
                    "",
                    "end",
                    values=(
                        order.order_id,
                        order.full_name,
                        order_date,
                        order.order_status
                    )
                )

            self.count_label.config(
                text=f"Всего заказов: {len(orders)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить заказы:\n{error}"
            )

    def get_selected_order_id(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Выбор заказа",
                "Сначала выберите заказ в таблице."
            )
            return None

        return self.table.item(
            selected[0]
        )["values"][0]

    def process_order(self):

        order_id = self.get_selected_order_id()

        if order_id is None:
            return

        try:
            start_order_processing(order_id)

            messagebox.showinfo(
                "Заказ",
                f"Заказ № {order_id} переведён в обработку."
            )

            self.load_orders()

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось изменить статус заказа:\n{error}"
            )

    def finish_order(self):

        order_id = self.get_selected_order_id()

        if order_id is None:
            return

        answer = messagebox.askyesno(
            "Завершение заказа",
            f"Вы действительно хотите завершить заказ № {order_id}?\n\n"
            "После завершения товары будут списаны со склада."
        )

        if not answer:
            return

        try:
            complete_order(order_id)

            messagebox.showinfo(
                "Заказ завершён",
                f"Заказ № {order_id} успешно выполнен.\n"
                "Складские остатки обновлены."
            )

            self.load_orders()

        except Exception as error:
            messagebox.showerror(
                "Ошибка завершения заказа",
                f"Не удалось завершить заказ:\n{error}"
            )

    def show_order_items(self):

        order_id = self.get_selected_order_id()

        if order_id is None:
            return

        try:
            items = get_order_items(order_id)

            if not items:
                messagebox.showinfo(
                    "Состав заказа",
                    "В этом заказе нет товарных позиций."
                )
                return

            window = tk.Toplevel(self.parent)
            window.title(f"Состав заказа № {order_id}")
            window.geometry("750x400")
            window.configure(bg="#F5F7F0")

            tk.Label(
                window,
                text=f"Состав заказа № {order_id}",
                font=("Segoe UI", 17, "bold"),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(
                anchor="w",
                padx=20,
                pady=15
            )

            columns = (
                "id",
                "product",
                "quantity",
                "price",
                "cost"
            )

            table = ttk.Treeview(
                window,
                columns=columns,
                show="headings"
            )

            titles = {
                "id": "ID",
                "product": "Товар",
                "quantity": "Количество",
                "price": "Цена продажи",
                "cost": "Закупочная цена"
            }

            for column in columns:
                table.heading(
                    column,
                    text=titles[column]
                )

                table.column(
                    column,
                    anchor="center",
                    width=130
                )

            table.pack(
                fill="both",
                expand=True,
                padx=20,
                pady=10
            )

            total = 0

            for item in items:

                total += item.quantity * item.unit_price

                table.insert(
                    "",
                    "end",
                    values=(
                        item.item_id,
                        item.product_name,
                        item.quantity,
                        f"{item.unit_price:.2f} ₽",
                        f"{item.unit_cost:.2f} ₽"
                    )
                )

            tk.Label(
                window,
                text=f"Итого: {total:.2f} ₽",
                font=("Segoe UI", 13, "bold"),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(
                anchor="e",
                padx=25,
                pady=15
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось получить состав заказа:\n{error}"
            )

    def open_create_order(self):

        OrderCreateView(
            self.parent,
            on_created=self.load_orders
        )
