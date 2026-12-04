
import tkinter as tk
from tkinter import ttk, messagebox

from database.clients import get_all_clients, add_client
from database.products import get_all_products
from database.orders import create_order


class OrderCreateView:

    def __init__(self, parent, on_created=None):
        self.parent = parent
        self.on_created = on_created
        self.product_rows = []
        self.products = []
        self.clients = []

        self.window = tk.Toplevel(parent)
        self.window.title("Создание заказа — FloraFable")
        self.window.geometry("1000x650")
        self.window.minsize(850, 550)
        self.window.configure(bg="#F5F7F0")

        self.load_reference_data()

        if self.window.winfo_exists():
            self.create_interface()

    def load_reference_data(self):

        try:
            self.clients = get_all_clients()
            self.products = get_all_products()

            self.client_map = {
                f"{client.client_id} — {client.full_name}":
                client.client_id
                for client in self.clients
            }

            self.product_map = {
                f"{product.product_id} — {product.product_name}":
                product
                for product in self.products
            }

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить справочники:\n{error}",
                parent=self.window
            )

            self.window.destroy()

    def create_interface(self):

        tk.Label(
            self.window,
            text="Новый заказ",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", padx=25, pady=(20, 15))

        # Выбор клиента

        client_frame = tk.Frame(
            self.window,
            bg="#F5F7F0"
        )

        client_frame.pack(
            fill="x",
            padx=25,
            pady=5
        )

        tk.Label(
            client_frame,
            text="Клиент:",
            font=("Segoe UI", 11),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(side="left", padx=(0, 15))

        self.client_combo = ttk.Combobox(
            client_frame,
            values=list(self.client_map.keys()),
            state="readonly"
        )

        self.client_combo.pack(
            side="left",
            fill="x",
            expand=True
        )

        if self.clients:
            self.client_combo.current(0)

        tk.Button(
            client_frame,
            text="+ Новый клиент",
            command=self.open_new_client_window,
            font=("Segoe UI", 10),
            bg="#718F76",
            fg="white",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2"
        ).pack(side="left", padx=(10, 0))

        # Заголовок товаров

        tk.Label(
            self.window,
            text="Товары в заказе",
            font=("Segoe UI", 14, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", padx=25, pady=(20, 10))

        self.items_table = tk.Frame(
            self.window,
            bg="#F5F7F0"
        )

        self.items_table.pack(
            fill="x",
            padx=25
        )

        self.items_table.grid_columnconfigure(
            0, weight=6, minsize=300
        )
        self.items_table.grid_columnconfigure(
            1, weight=1, minsize=125
        )
        self.items_table.grid_columnconfigure(
            2, weight=1, minsize=135
        )
        self.items_table.grid_columnconfigure(
            3, weight=0, minsize=125
        )

        headers = [
            ("Товар", 0, "w"),
            ("Количество", 1, "center"),
            ("Цена", 2, "center"),
            ("", 3, "center")
        ]

        for title, column, anchor in headers:

            tk.Label(
                self.items_table,
                text=title,
                font=("Segoe UI", 10, "bold"),
                bg="#F5F7F0",
                fg="#304A37",
                anchor=anchor
            ).grid(
                row=0,
                column=column,
                sticky="ew",
                padx=5,
                pady=(0, 8)
            )

        # Нижняя панель

        bottom_frame = tk.Frame(
            self.window,
            bg="#F5F7F0"
        )

        bottom_frame.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=20
        )

        self.total_label = tk.Label(
            bottom_frame,
            text="Итого: 0.00 ₽",
            font=("Segoe UI", 16, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        )

        self.total_label.pack(
            anchor="e",
            pady=(0, 15)
        )

        buttons_frame = tk.Frame(
            bottom_frame,
            bg="#F5F7F0"
        )

        buttons_frame.pack(fill="x")

        tk.Button(
            buttons_frame,
            text="+ Добавить товар",
            command=self.add_product_row,
            bg="#718F76",
            fg="white",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2"
        ).pack(side="left")

        tk.Button(
            buttons_frame,
            text="Создать заказ",
            command=self.save_order,
            font=("Segoe UI", 11, "bold"),
            bg="#426B50",
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2"
        ).pack(side="right")

        self.add_product_row()

    # --------------------------------
    # Добавление нового клиента
    # --------------------------------

    def open_new_client_window(self):

        window = tk.Toplevel(self.window)
        window.title("Новый клиент — FloraFable")
        window.geometry("450x430")
        window.resizable(False, False)
        window.configure(bg="#F5F7F0")

        window.transient(self.window)
        window.grab_set()

        tk.Label(
            window,
            text="Регистрация клиента",
            font=("Segoe UI", 18, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(pady=(20, 5))

        tk.Label(
            window,
            text="Введите контактные данные покупателя",
            font=("Segoe UI", 10),
            bg="#F5F7F0",
            fg="#718071"
        ).pack(pady=(0, 15))

        form = tk.Frame(
            window,
            bg="#F5F7F0"
        )

        form.pack(
            fill="x",
            padx=30
        )

        fields = [
            ("ФИО *", "full_name"),
            ("Телефон", "phone"),
            ("Электронная почта", "email"),
            ("Адрес", "address")
        ]

        entries = {}

        for label_text, field_name in fields:

            tk.Label(
                form,
                text=label_text,
                font=("Segoe UI", 10),
                bg="#F5F7F0",
                fg="#304A37"
            ).pack(anchor="w", pady=(7, 3))

            entry = ttk.Entry(
                form,
                font=("Segoe UI", 10)
            )

            entry.pack(fill="x")

            entries[field_name] = entry

        def save_new_client():

            full_name = entries["full_name"].get().strip()
            phone = entries["phone"].get().strip()
            email = entries["email"].get().strip()
            address = entries["address"].get().strip()

            if not full_name:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите ФИО покупателя.",
                    parent=window
                )
                return

            if email and (
                "@" not in email or "." not in email.split("@")[-1]
            ):
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите корректный адрес электронной почты.",
                    parent=window
                )
                return

            try:
                # Сохраняем клиента и получаем его ID.
                new_client_id = add_client(
                    full_name,
                    phone,
                    email,
                    address
                )

                # Обновляем список клиентов.
                self.clients = get_all_clients()

                self.client_map = {
                    f"{client.client_id} — {client.full_name}":
                    client.client_id
                    for client in self.clients
                }

                self.client_combo["values"] = list(
                    self.client_map.keys()
                )

                # Автоматически выбираем нового клиента.
                for client_key, client_id in self.client_map.items():

                    if client_id == new_client_id:
                        self.client_combo.set(client_key)
                        break

                messagebox.showinfo(
                    "Клиент добавлен",
                    f"Покупатель «{full_name}» успешно зарегистрирован.",
                    parent=window
                )

                window.destroy()

            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось добавить клиента:\n{error}",
                    parent=window
                )

        tk.Button(
            window,
            text="Сохранить клиента",
            command=save_new_client,
            font=("Segoe UI", 10, "bold"),
            bg="#426B50",
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2"
        ).pack(pady=22)

    # --------------------------------
    # Работа с товарами
    # --------------------------------

    def add_product_row(self):

        if not self.products:
            messagebox.showwarning(
                "Нет товаров",
                "В каталоге пока нет товаров.",
                parent=self.window
            )
            return

        row_data = {}

        product_combo = ttk.Combobox(
            self.items_table,
            values=list(self.product_map.keys()),
            state="readonly"
        )

        quantity = tk.Spinbox(
            self.items_table,
            from_=1,
            to=10000,
            width=8,
            justify="center",
            command=self.update_total
        )

        quantity.delete(0, "end")
        quantity.insert(0, "1")

        price_label = tk.Label(
            self.items_table,
            text="0.00 ₽",
            anchor="center",
            bg="#F5F7F0",
            fg="#304A37"
        )

        remove_button = tk.Button(
            self.items_table,
            text="Убрать товар",
            command=lambda item=row_data:
                self.remove_product_row(item),
            bg="#E5EBDD",
            fg="#304A37",
            relief="flat",
            cursor="hand2"
        )

        row_data.update({
            "product": product_combo,
            "quantity": quantity,
            "price": price_label,
            "remove": remove_button
        })

        product_combo.bind(
            "<<ComboboxSelected>>",
            lambda event: self.update_total()
        )

        quantity.bind(
            "<KeyRelease>",
            lambda event: self.update_total()
        )

        quantity.bind(
            "<FocusOut>",
            lambda event: self.update_total()
        )

        self.product_rows.append(row_data)

        product_combo.current(0)

        self.refresh_product_rows()
        self.update_total()

    def refresh_product_rows(self):

        for row_index, item in enumerate(
            self.product_rows,
            start=1
        ):

            item["product"].grid(
                row=row_index,
                column=0,
                sticky="ew",
                padx=5,
                pady=5
            )

            item["quantity"].grid(
                row=row_index,
                column=1,
                sticky="n",
                padx=5,
                pady=5
            )

            item["price"].grid(
                row=row_index,
                column=2,
                sticky="n",
                padx=5,
                pady=5
            )

            item["remove"].grid(
                row=row_index,
                column=3,
                sticky="n",
                padx=5,
                pady=5
            )

    def remove_product_row(self, item):

        if len(self.product_rows) <= 1:
            messagebox.showwarning(
                "Внимание",
                "В заказе должна остаться хотя бы одна позиция.",
                parent=self.window
            )
            return

        self.product_rows.remove(item)

        for widget in item.values():
            widget.destroy()

        self.refresh_product_rows()
        self.update_total()

    def update_total(self):

        total = 0.0

        for item in self.product_rows:

            product = self.product_map.get(
                item["product"].get()
            )

            if product is None:
                continue

            try:
                quantity = int(item["quantity"].get())

                if quantity < 0:
                    quantity = 0

            except ValueError:
                quantity = 0

            price = float(product.sale_price)

            item["price"].config(
                text=f"{price:.2f} ₽"
            )

            total += price * quantity

        self.total_label.config(
            text=f"Итого: {total:.2f} ₽"
        )

    # --------------------------------
    # Создание заказа
    # --------------------------------

    def save_order(self):

        client_key = self.client_combo.get()

        if not client_key:
            messagebox.showwarning(
                "Клиент не выбран",
                "Выберите клиента.",
                parent=self.window
            )
            return

        client_id = self.client_map[client_key]

        items = []
        selected_products = set()

        try:
            for item in self.product_rows:

                product = self.product_map.get(
                    item["product"].get()
                )

                if product is None:
                    raise ValueError(
                        "Выберите товар во всех строках."
                    )

                try:
                    quantity = int(item["quantity"].get())

                except ValueError:
                    raise ValueError(
                        "Введите целое количество товара."
                    )

                if quantity <= 0:
                    raise ValueError(
                        "Количество должно быть больше нуля."
                    )

                if product.product_id in selected_products:
                    raise ValueError(
                        "Один товар нельзя добавлять несколькими строками. "
                        "Измените количество в одной строке."
                    )

                selected_products.add(product.product_id)

                items.append((
                    product.product_id,
                    quantity
                ))

            if not items:
                raise ValueError(
                    "Добавьте хотя бы один товар."
                )

            result = create_order(client_id, items)

            if result is None:
                raise RuntimeError(
                    "Не получен номер созданного заказа. "
                    "Проверьте список заказов в базе данных."
                )

            order_id = (
                result.order_id
                if hasattr(result, "order_id")
                else result[0]
            )

            messagebox.showinfo(
                "Заказ создан",
                f"Заказ № {order_id} успешно создан!",
                parent=self.window
            )

            if self.on_created:
                self.on_created()

            self.window.destroy()

        except Exception as error:
            messagebox.showerror(
                "Ошибка создания заказа",
                str(error),
                parent=self.window
            )
