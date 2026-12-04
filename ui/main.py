import tkinter as tk
from tkinter import ttk


class FloraFableApp:

    def __init__(self, root):
        self.root = root
        self.root.title("FloraFable — Управление цветочным магазином")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.root.configure(bg="#F5F7F0")

        self.create_header()
        self.create_sidebar()
        self.create_main_area()

    def create_header(self):
        header = tk.Frame(self.root, bg="#426B50", height=75)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="FloraFable",
            font=("Segoe UI", 23, "bold"),
            bg="#426B50",
            fg="white"
        ).pack(side="left", padx=25, pady=15)

        tk.Label(
            header,
            text="Система управления цветочным магазином",
            font=("Segoe UI", 11),
            bg="#426B50",
            fg="white"
        ).pack(side="right", padx=25)

    def create_sidebar(self):
        sidebar = tk.Frame(self.root, bg="#E5EBDD", width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        sections = [
            "Главная",
            "Каталог товаров",
            "Категории",
            "Клиенты",
            "Заказы",
            "Склад",
            "Оплаты"
        ]

        for section in sections:
            tk.Button(
                sidebar,
                text=section,
                font=("Segoe UI", 11),
                bg="#E5EBDD",
                fg="#304A37",
                activebackground="#CAD9C7",
                relief="flat",
                anchor="w",
                padx=20,
                pady=13
            ).pack(fill="x", padx=8, pady=3)

    def create_main_area(self):
        self.content = tk.Frame(
            self.root,
            bg="#F5F7F0"
        )
        self.content.pack(
            side="right",
            expand=True,
            fill="both",
            padx=30,
            pady=30
        )

        tk.Label(
            self.content,
            text="Добро пожаловать в FloraFable!",
            font=("Segoe UI", 23, "bold"),
            bg="#F5F7F0",
            fg="#304A37"
        ).pack(anchor="w", pady=(10, 10))

        tk.Label(
            self.content,
            text="Управление ассортиментом, заказами и складом",
            font=("Segoe UI", 12),
            bg="#F5F7F0",
            fg="#718071"
        ).pack(anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    app = FloraFableApp(root)
    root.mainloop()