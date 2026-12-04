
import tkinter as tk
from tkinter import ttk, messagebox

from database.payments import (
    get_all_payments,
    get_unpaid_completed_orders,
    add_payment
)


class PaymentsView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_payments()

    def create_interface(self):

        tk.Label(
            self.parent,
            text="Оплаты",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        toolbar = tk.Frame(
            self.parent,
            bg="#F5F7F0"
        )
        toolbar.pack(fill="x", pady=(0, 15))

        tk.Button(
            toolbar,
            text="Обновить данные",
            command=self.load_payments,
            font=("Segoe UI", 10),
            bg="#426B50",
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left")

        tk.Button(
            toolbar,
            text="+ Зарегистрировать оплату",
            command=self.open_payment_window,
            font=("Segoe UI", 10),
            bg="#718F76",
            fg="white",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=10)

        table_frame = tk.Frame(
            self.parent,
            bg="#F5F7F0"
        )
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id",
            "order",
            "client",
            "date",
            "amount",
            "method",
            "status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID оплаты",
            "order": "№ заказа",
            "client": "Клиент",
            "date": "Дата оплаты",
            "amount": "Сумма",
            "method": "Способ оплаты",
            "status": "Статус"
        }

        widths = {
            "id": 80,
            "order": 85,
            "client": 170,
            "date": 145,
            "amount": 110,
            "method": 140,
            "status": 140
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

    def load_payments(self):

        try:
            payments = get_all_payments()

            for item in self.table.get_children():
                self.table.delete(item)

            for payment in payments:

                payment_date = (
                    payment.payment_date.strftime(
                        "%d.%m.%Y %H:%M"
                    )
                    if payment.payment_date
                    else "Не указана"
                )

                self.table.insert(
                    "",
                    "end",
                    values=(
                        payment.payment_id,
                        payment.order_id,
                        payment.full_name,
                        payment_date,
                        f"{payment.amount:.2f} ₽",
                        payment.payment_method,
                        payment.payment_status
                    )
                )

            self.count_label.config(
                text=f"Всего записей об оплате: {len(payments)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить оплаты:\n{error}"
            )

    def open_payment_window(self):

        try:
            orders = get_unpaid_completed_orders()

            if not orders:
                messagebox.showinfo(
                    "Регистрация оплаты",
                    "Нет выполненных заказов, ожидающих оплаты."
                )
                return

            window = tk.Toplevel(self.parent)
            window.title("Регистрация оплаты")
            window.geometry("450x300")
            window.resizable(False, False)
            window.configure(bg="#F5F7F0")

            tk.Label(
                window,
                text="Регистрация оплаты",
                font=("Segoe UI", 18, "bold"),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(pady=(20, 15))

            tk.Label(
                window,
                text="Выберите заказ:",
                font=("Segoe UI", 11),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(anchor="w", padx=30)

            order_options = {}

            for order in orders:
                label = (
                    f"Заказ № {order.order_id} | "
                    f"{order.full_name} | "
                    f"{order.total:.2f} ₽"
                )
                order_options[label] = order.order_id

            order_var = tk.StringVar()

            order_combo = ttk.Combobox(
                window,
                textvariable=order_var,
                values=list(order_options.keys()),
                state="readonly",
                font=("Segoe UI", 10),
                width=48
            )

            order_combo.pack(padx=30, pady=8)

            if order_options:
                order_combo.current(0)

            tk.Label(
                window,
                text="Способ оплаты:",
                font=("Segoe UI", 11),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(anchor="w", padx=30, pady=(10, 0))

            method_var = tk.StringVar(value="Карта")

            method_combo = ttk.Combobox(
                window,
                textvariable=method_var,
                values=["Карта", "Наличные"],
                state="readonly",
                font=("Segoe UI", 10),
                width=20
            )

            method_combo.pack(
                anchor="w",
                padx=30,
                pady=8
            )

            def save_payment():

                selected_order = order_var.get()

                if not selected_order:
                    messagebox.showwarning(
                        "Выбор заказа",
                        "Выберите заказ.",
                        parent=window
                    )
                    return

                order_id = order_options[selected_order]
                method = method_var.get()

                answer = messagebox.askyesno(
                    "Подтверждение",
                    f"Зарегистрировать оплату заказа № {order_id}?",
                    parent=window
                )

                if not answer:
                    return

                try:
                    add_payment(order_id, method)

                    messagebox.showinfo(
                        "Оплата",
                        "Оплата успешно зарегистрирована.",
                        parent=window
                    )

                    window.destroy()
                    self.load_payments()

                except Exception as error:
                    messagebox.showerror(
                        "Ошибка регистрации оплаты",
                        str(error),
                        parent=window
                    )

            tk.Button(
                window,
                text="Зарегистрировать оплату",
                command=save_payment,
                font=("Segoe UI", 10),
                bg="#426B50",
                fg="white",
                relief="flat",
                padx=15,
                pady=9,
                cursor="hand2"
            ).pack(pady=20)

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось открыть регистрацию оплаты:\n{error}"
            )
