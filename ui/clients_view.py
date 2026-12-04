
import tkinter as tk
from tkinter import ttk, messagebox

from database.clients import (
    get_all_clients,
    get_client_by_id,
    add_client,
    update_client,
    delete_client
)


class ClientsView:

    def __init__(self, parent):
        self.parent = parent
        self.create_interface()
        self.load_clients()

    def create_interface(self):

        # Заголовок
        tk.Label(
            self.parent,
            text="Клиенты",
            font=("Segoe UI", 22, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(0, 15))

        # Панель инструментов
        toolbar = tk.Frame(self.parent, bg="#F5F7F0")
        toolbar.pack(fill="x", pady=(0, 15))

        buttons = [
            ("Добавить клиента", self.add_client, "#426B50"),
            ("Редактировать", self.edit_client, "#718F76"),
            ("Удалить", self.remove_client, "#A85C52"),
            ("Обновить данные", self.load_clients, "#718071")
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

        # Таблица клиентов
        table_frame = tk.Frame(self.parent, bg="#F5F7F0")
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id",
            "name",
            "phone",
            "email",
            "address"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "ФИО клиента",
            "phone": "Телефон",
            "email": "Электронная почта",
            "address": "Адрес"
        }

        widths = {
            "id": 55,
            "name": 180,
            "phone": 130,
            "email": 200,
            "address": 220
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
            lambda event: self.edit_client()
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

    def load_clients(self):

        try:
            clients = get_all_clients()

            for item in self.table.get_children():
                self.table.delete(item)

            for client in clients:
                self.table.insert(
                    "",
                    "end",
                    values=(
                        client.client_id,
                        client.full_name,
                        client.phone or "",
                        client.email or "",
                        client.address or ""
                    )
                )

            self.count_label.config(
                text=f"Всего клиентов: {len(clients)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить клиентов:\n{error}"
            )

    def get_selected_client_id(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Клиент не выбран",
                "Сначала выберите клиента в таблице."
            )
            return None

        values = self.table.item(selected[0], "values")
        return int(values[0])

    def add_client(self):
        self.open_client_form()

    def edit_client(self):

        client_id = self.get_selected_client_id()

        if client_id is None:
            return

        self.open_client_form(client_id)

    def open_client_form(self, client_id=None):

        client = None

        if client_id is not None:
            try:
                client = get_client_by_id(client_id)
            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось загрузить клиента:\n{error}"
                )
                return

            if client is None:
                messagebox.showerror(
                    "Ошибка",
                    "Клиент не найден."
                )
                self.load_clients()
                return

        window = tk.Toplevel(self.parent)

        window.title(
            "Добавление клиента" if client is None
            else "Редактирование клиента"
        )

        window.geometry("450x480")
        window.resizable(False, False)
        window.configure(bg="#F5F7F0")
        window.transient(self.parent)
        window.grab_set()

        tk.Label(
            window,
            text=(
                "Новый клиент" if client is None
                else "Редактирование клиента"
            ),
            font=("Segoe UI", 18, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(pady=(25, 20))

        form = tk.Frame(window, bg="#F5F7F0")
        form.pack(fill="x", padx=30)

        # ФИО
        tk.Label(
            form,
            text="ФИО клиента:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        name_entry = ttk.Entry(form)
        name_entry.pack(fill="x", pady=(5, 15))

        # Телефон
        tk.Label(
            form,
            text="Телефон:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        phone_entry = ttk.Entry(form)
        phone_entry.pack(fill="x", pady=(5, 15))

        # Электронная почта
        tk.Label(
            form,
            text="Электронная почта:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        email_entry = ttk.Entry(form)
        email_entry.pack(fill="x", pady=(5, 15))

        # Адрес
        tk.Label(
            form,
            text="Адрес:",
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w")

        address_entry = ttk.Entry(form)
        address_entry.pack(fill="x", pady=(5, 15))

        # Заполнение при редактировании
        if client is not None:
            name_entry.insert(0, client.full_name)
            phone_entry.insert(0, client.phone or "")
            email_entry.insert(0, client.email or "")
            address_entry.insert(0, client.address or "")

        def save():

            full_name = name_entry.get().strip()
            phone = phone_entry.get().strip()
            email = email_entry.get().strip()
            address = address_entry.get().strip()

            if not full_name:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите ФИО клиента.",
                    parent=window
                )
                return

            if not phone:
                messagebox.showwarning(
                    "Проверка данных",
                    "Введите номер телефона.",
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
                if client is None:
                    add_client(
                        full_name,
                        phone,
                        email or None,
                        address or None
                    )
                    message = "Клиент успешно добавлен."

                else:
                    update_client(
                        client_id,
                        full_name,
                        phone,
                        email or None,
                        address or None
                    )
                    message = "Данные клиента успешно изменены."

                window.destroy()
                self.load_clients()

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

    def remove_client(self):

        client_id = self.get_selected_client_id()

        if client_id is None:
            return

        selected = self.table.selection()
        values = self.table.item(selected[0], "values")
        client_name = values[1]

        confirm = messagebox.askyesno(
            "Удаление клиента",
            f"Вы действительно хотите удалить клиента "
            f"«{client_name}»?"
        )

        if not confirm:
            return

        try:
            delete_client(client_id)

            self.load_clients()

            messagebox.showinfo(
                "Успешно",
                "Клиент удалён."
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка удаления",
                "Не удалось удалить клиента.\n\n"
                "Возможно, у него уже есть связанные заказы.\n\n"
                f"Подробности: {error}"
            )
