
import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, InvalidOperation

from database.products import (
    get_all_products,
    get_all_categories,
    get_product_by_id,
    add_product,
    update_product,
    delete_product
)


class ProductsView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_products()

    def create_interface(self):

        # Заголовок
        tk.Label(
            self.parent,
            text="Каталог товаров",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        # Панель инструментов
        toolbar = tk.Frame(self.parent, bg="#F5F7F0")
        toolbar.pack(fill="x", pady=(0, 15))

        buttons = [
            ("Добавить товар", self.add_product, "#426B50"),
            ("Редактировать", self.edit_product, "#718F76"),
            ("Удалить", self.remove_product, "#A85C52"),
            ("Обновить данные", self.load_products, "#718071")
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
                padx=13,
                pady=8,
                cursor="hand2"
            ).pack(side="left", padx=(0, 8))

        # Таблица товаров
        table_frame = tk.Frame(self.parent, bg="#F5F7F0")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id",
            "name",
            "category",
            "sale_price",
            "purchase_price"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "Название товара",
            "category": "Категория",
            "sale_price": "Цена продажи",
            "purchase_price": "Закупочная цена"
        }

        widths = {
            "id": 55,
            "name": 250,
            "category": 180,
            "sale_price": 140,
            "purchase_price": 160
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

        # Двойной щелчок открывает редактирование
        self.table.bind(
            "<Double-1>",
            lambda event: self.edit_product()
        )

        # Количество записей
        self.count_label = tk.Label(
            self.parent,
            text="",
            font=("Segoe UI", 10),
            bg="#F5F7F0",
            fg="#718071"
        )
        self.count_label.pack(anchor="w", pady=10)

    def load_products(self):

        try:
            products = get_all_products()

            for item in self.table.get_children():
                self.table.delete(item)

            for product in products:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        product.product_id,
                        product.product_name,
                        product.category_name,
                        f"{product.sale_price:.2f} ₽",
                        f"{product.purchase_price:.2f} ₽"
                    )
                )

            self.count_label.config(
                text=f"Всего товаров: {len(products)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить товары:\n{error}"
            )

    def get_selected_product_id(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Товар не выбран",
                "Сначала выберите товар в таблице."
            )
            return None

        values = self.table.item(selected[0], "values")
        return int(values[0])

    def add_product(self):
        self.open_product_form()

    def edit_product(self):

        product_id = self.get_selected_product_id()

        if product_id is None:
            return

        self.open_product_form(product_id)

    def open_product_form(self, product_id=None):

        try:
            categories = get_all_categories()
        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить категории:\n{error}"
            )
            return

        if not categories:
            messagebox.showwarning(
                "Нет категорий",
                "Сначала добавьте хотя бы одну категорию."
            )
            return

        category_map = {
            category.category_name: category.category_id
            for category in categories
        }

        product = None

        if product_id is not None:
            try:
                product = get_product_by_id(product_id)
            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось загрузить товар:\n{error}"
                )
                return

            if product is None:
                messagebox.showerror(
                    "Ошибка",
                    "Товар не найден."
                )
                self.load_products()
                return

        window = tk.Toplevel(self.parent)
        window.title(
            "Добавление товара" if product is None
            else "Редактирование товара"
        )
        window.geometry("450x430")
        window.resizable(False, False)
        window.configure(bg="#F5F7F0")
        window.transient(self.parent)
        window.grab_set()

        tk.Label(
            window,
            text=(
                "Новый товар" if product is None
                else "Редактирование товара"
            ),
            font=("Segoe UI", 18, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(pady=(20, 20))

        form = tk.Frame(window, bg="#F5F7F0")
        form.pack(fill="x", padx=30)

        tk.Label(
            form,
            text="Название товара:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        name_entry = ttk.Entry(form)
        name_entry.pack(fill="x", pady=(5, 15))

        tk.Label(
            form,
            text="Категория:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        category_combo = ttk.Combobox(
            form,
            values=list(category_map.keys()),
            state="readonly"
        )
        category_combo.pack(fill="x", pady=(5, 15))

        tk.Label(
            form,
            text="Цена продажи (₽):",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        sale_entry = ttk.Entry(form)
        sale_entry.pack(fill="x", pady=(5, 15))

        tk.Label(
            form,
            text="Закупочная цена (₽):",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        purchase_entry = ttk.Entry(form)
        purchase_entry.pack(fill="x", pady=(5, 15))

        if product is not None:
            name_entry.insert(0, product.product_name)
            sale_entry.insert(0, str(product.sale_price))
            purchase_entry.insert(0, str(product.purchase_price))

            for category in categories:
                if category.category_id == product.category_id:
                    category_combo.set(category.category_name)
                    break
        else:
            category_combo.current(0)

        def save():

            name = name_entry.get().strip()
            category_name = category_combo.get()

            if not name:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите название товара.",
                    parent=window
                )
                return

            if category_name not in category_map:
                messagebox.showwarning(
                    "Проверка данных",
                    "Выберите категорию.",
                    parent=window
                )
                return

            try:
                sale_price = Decimal(
                    sale_entry.get().strip().replace(",", ".")
                )
                purchase_price = Decimal(
                    purchase_entry.get().strip().replace(",", ".")
                )

                if not sale_price.is_finite() or not purchase_price.is_finite():
                    raise InvalidOperation

                if sale_price < 0 or purchase_price < 0:
                    raise ValueError

            except InvalidOperation:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите корректные числовые цены.",
                    parent=window
                )
                return

            except ValueError:
                messagebox.showwarning(
                    "Проверка данных",
                    "Цены не могут быть отрицательными.",
                    parent=window
                )
                return

            try:
                if product is None:
                    add_product(
                        name,
                        category_map[category_name],
                        sale_price,
                        purchase_price
                    )
                    message = "Товар успешно добавлен."
                else:
                    update_product(
                        product_id,
                        name,
                        category_map[category_name],
                        sale_price,
                        purchase_price
                    )
                    message = "Данные товара успешно изменены."

                window.destroy()
                self.load_products()

                messagebox.showinfo(
                    "Успешно",
                    message
                )

            except Exception as error:
                messagebox.showerror(
                    "Ошибка сохранения",
                    str(error),
                    parent=window
                )

        tk.Button(
            window,
            text="Сохранить",
            command=save,
            font=("Segoe UI", 10, "bold"),
            bg="#426B50",
            fg="white",
            relief="flat",
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(pady=15)

    def remove_product(self):

        product_id = self.get_selected_product_id()

        if product_id is None:
            return

        selected = self.table.selection()
        values = self.table.item(selected[0], "values")
        product_name = values[1]

        confirm = messagebox.askyesno(
            "Удаление товара",
            f"Вы действительно хотите удалить товар «{product_name}»?"
        )

        if not confirm:
            return

        try:
            delete_product(product_id)
            self.load_products()

            messagebox.showinfo(
                "Успешно",
                "Товар удалён."
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка удаления",
                "Не удалось удалить товар.\n\n"
                "Возможно, он уже используется в заказах "
                "или складских операциях.\n\n"
                f"Подробности: {error}"
            )
