
import tkinter as tk
from tkinter import ttk, messagebox

from database.categories import (
    get_all_categories,
    get_category_by_id,
    add_category,
    update_category,
    delete_category
)


class CategoriesView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_categories()

    def create_interface(self):

        # Заголовок
        tk.Label(
            self.parent,
            text="Категории товаров",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        # Панель инструментов
        toolbar = tk.Frame(self.parent, bg="#F5F7F0")
        toolbar.pack(fill="x", pady=(0, 15))

        buttons = [
            ("Добавить категорию", self.add_category, "#426B50"),
            ("Редактировать", self.edit_category, "#718F76"),
            ("Удалить", self.remove_category, "#A85C52"),
            ("Обновить данные", self.load_categories, "#718071")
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

        # Таблица
        table_frame = tk.Frame(self.parent, bg="#F5F7F0")
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "description")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "Название категории",
            "description": "Описание"
        }

        widths = {
            "id": 70,
            "name": 250,
            "description": 450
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

        self.table.bind(
            "<Double-1>",
            lambda event: self.edit_category()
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

    def load_categories(self):

        try:
            categories = get_all_categories()

            for item in self.table.get_children():
                self.table.delete(item)

            for category in categories:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        category.category_id,
                        category.category_name,
                        category.description or ""
                    )
                )

            self.count_label.config(
                text=f"Всего категорий: {len(categories)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить категории:\n{error}"
            )

    def get_selected_category_id(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Категория не выбрана",
                "Сначала выберите категорию в таблице."
            )
            return None

        values = self.table.item(selected[0], "values")
        return int(values[0])

    def add_category(self):
        self.open_category_form()

    def edit_category(self):

        category_id = self.get_selected_category_id()

        if category_id is None:
            return

        self.open_category_form(category_id)

    def open_category_form(self, category_id=None):

        category = None

        if category_id is not None:
            try:
                category = get_category_by_id(category_id)
            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось загрузить категорию:\n{error}"
                )
                return

            if category is None:
                messagebox.showerror(
                    "Ошибка",
                    "Категория не найдена."
                )
                self.load_categories()
                return

        window = tk.Toplevel(self.parent)
        window.title(
            "Добавление категории" if category is None
            else "Редактирование категории"
        )
        window.geometry("450x350")
        window.resizable(False, False)
        window.configure(bg="#F5F7F0")
        window.transient(self.parent)
        window.grab_set()

        tk.Label(
            window,
            text=(
                "Новая категория" if category is None
                else "Редактирование категории"
            ),
            font=("Segoe UI", 18, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(pady=(25, 20))

        form = tk.Frame(window, bg="#F5F7F0")
        form.pack(fill="x", padx=30)

        tk.Label(
            form,
            text="Название категории:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        name_entry = ttk.Entry(form)
        name_entry.pack(fill="x", pady=(5, 20))

        tk.Label(
            form,
            text="Описание:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        description_entry = tk.Text(
            form,
            height=4,
            font=("Segoe UI", 10),
            wrap="word"
        )
        description_entry.pack(fill="x", pady=(5, 15))

        if category is not None:
            name_entry.insert(0, category.category_name)
            description_entry.insert(
                "1.0",
                category.description or ""
            )

        def save():

            name = name_entry.get().strip()
            description = description_entry.get(
                "1.0",
                "end-1c"
            ).strip()

            if not name:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите название категории.",
                    parent=window
                )
                return

            try:
                if category is None:
                    add_category(name, description)
                    message = "Категория успешно добавлена."
                else:
                    update_category(
                        category_id,
                        name,
                        description
                    )
                    message = "Категория успешно изменена."

                window.destroy()
                self.load_categories()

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
        ).pack(pady=10)

    def remove_category(self):

        category_id = self.get_selected_category_id()

        if category_id is None:
            return

        selected = self.table.selection()
        values = self.table.item(selected[0], "values")
        category_name = values[1]

        confirm = messagebox.askyesno(
            "Удаление категории",
            f"Вы действительно хотите удалить категорию "
            f"«{category_name}»?"
        )

        if not confirm:
            return

        try:
            delete_category(category_id)

            self.load_categories()

            messagebox.showinfo(
                "Успешно",
                "Категория удалена."
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка удаления",
                "Не удалось удалить категорию.\n\n"
                "Возможно, к ней привязаны товары.\n\n"
                f"Подробности: {error}"
            )
