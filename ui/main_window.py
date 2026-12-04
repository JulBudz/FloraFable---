
import tkinter as tk

from ui.products_view import ProductsView
from ui.clients_view import ClientsView
from ui.orders_view import OrdersView
from ui.categories_view import CategoriesView
from ui.stock_view import StockView
from ui.payments_view import PaymentsView


class MainWindow:

    def __init__(self, root):
        self.root = root

        self.root.title("FloraFable — Управление цветочным магазином")
        self.root.geometry("1200x760")
        self.root.minsize(950, 650)
        self.root.configure(bg="#F7F5EF")

        self.colors = {
            "green": "#426B50",
            "dark": "#304A37",
            "sage": "#E5EBDD",
            "sage_light": "#EEF2E8",
            "cream": "#F7F5EF",
            "white": "#FFFFFF",
            "pink": "#F5E3E2",
            "pink_dark": "#B97879",
            "peach": "#F8E8D8",
            "text": "#405344",
            "muted": "#89958A",
            "border": "#E5E8DF"
        }

        self.menu_buttons = {}

        self.create_header()
        self.create_sidebar()
        self.create_content()

        self.show_home()

    # -------------------------------
    # Верхняя панель
    # -------------------------------

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=self.colors["green"],
            height=82
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        left = tk.Frame(
            header,
            bg=self.colors["green"]
        )
        left.pack(side="left", padx=30)

        tk.Label(
            left,
            text="❀",
            font=("Segoe UI", 25),
            bg=self.colors["green"],
            fg="#F4D9D8"
        ).pack(side="left", padx=(0, 10))

        tk.Label(
            left,
            text="FloraFable",
            font=("Segoe UI", 25, "bold"),
            bg=self.colors["green"],
            fg="white"
        ).pack(side="left")

        tk.Label(
            header,
            text="СИСТЕМА УПРАВЛЕНИЯ ЦВЕТОЧНЫМ МАГАЗИНОМ",
            font=("Segoe UI", 9, "bold"),
            bg=self.colors["green"],
            fg="#E1EADF"
        ).pack(side="right", padx=30)

    # -------------------------------
    # Боковое меню
    # -------------------------------

    def create_sidebar(self):

        sidebar = tk.Frame(
            self.root,
            bg=self.colors["sage"],
            width=225
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="МЕНЮ",
            font=("Segoe UI", 9, "bold"),
            bg=self.colors["sage"],
            fg=self.colors["muted"]
        ).pack(anchor="w", padx=25, pady=(28, 15))

        menu_items = [
            ("⌂", "Главная", self.show_home),
            ("✿", "Каталог товаров", self.open_products),
            ("❀", "Категории", self.open_categories),
            ("♙", "Клиенты", self.open_clients),
            ("▤", "Заказы", self.open_orders),
            ("▦", "Склад", self.open_stock),
            ("♡", "Оплаты", self.open_payments)
        ]

        for icon, title, command in menu_items:

            button = tk.Button(
                sidebar,
                text=f"  {icon}     {title}",
                command=command,
                font=("Segoe UI", 11),
                bg=self.colors["sage"],
                fg=self.colors["text"],
                activebackground="#D4E0D0",
                activeforeground=self.colors["dark"],
                relief="flat",
                anchor="w",
                padx=15,
                pady=13,
                cursor="hand2",
                bd=0
            )

            button.pack(
                fill="x",
                padx=12,
                pady=3
            )

            self.menu_buttons[title] = button

        tk.Frame(
            sidebar,
            bg="#D2DDCE",
            height=1
        ).pack(fill="x", padx=22, pady=(25, 15))

        tk.Label(
            sidebar,
            text="FloraFable",
            font=("Segoe UI", 15, "bold"),
            bg=self.colors["sage"],
            fg=self.colors["green"]
        ).pack(anchor="w", padx=25)

        tk.Label(
            sidebar,
            text="Цветы с заботой ♡",
            font=("Segoe UI", 9, "italic"),
            bg=self.colors["sage"],
            fg=self.colors["muted"]
        ).pack(anchor="w", padx=25, pady=(3, 0))

    # -------------------------------
    # Рабочая область
    # -------------------------------

    def create_content(self):

        self.content = tk.Frame(
            self.root,
            bg=self.colors["cream"]
        )

        self.content.pack(
            side="right",
            expand=True,
            fill="both",
            padx=0,
            pady=0
        )

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # -------------------------------
    # Подсветка меню
    # -------------------------------

    def set_active_menu(self, active):

        for title, button in self.menu_buttons.items():

            if title == active:
                button.config(
                    bg="#FFFFFF",
                    fg=self.colors["green"],
                    font=("Segoe UI", 11, "bold")
                )
            else:
                button.config(
                    bg=self.colors["sage"],
                    fg=self.colors["text"],
                    font=("Segoe UI", 11)
                )

    # -------------------------------
    # Главная страница
    # -------------------------------

    def show_home(self):

        self.clear_content()
        self.set_active_menu("Главная")

        page = tk.Frame(
            self.content,
            bg=self.colors["cream"]
        )

        page.pack(
            fill="both",
            expand=True,
            padx=28,
            pady=25
        )

        # Приветственный баннер

        hero = tk.Frame(
            page,
            bg="#E7EDE2",
            height=180
        )

        hero.pack(fill="x", pady=(0, 25))
        hero.pack_propagate(False)

        hero_text = tk.Frame(
            hero,
            bg="#E7EDE2"
        )

        hero_text.pack(
            side="left",
            fill="both",
            expand=True,
            padx=28,
            pady=22
        )

        tk.Label(
            hero_text,
            text="ДОБРО ПОЖАЛОВАТЬ!",
            font=("Segoe UI", 9, "bold"),
            bg="#E7EDE2",
            fg=self.colors["pink_dark"]
        ).pack(anchor="w")

        tk.Label(
            hero_text,
            text="FloraFable",
            font=("Segoe UI", 29, "bold"),
            bg="#E7EDE2",
            fg=self.colors["dark"]
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            hero_text,
            text="Пространство красоты, цветов и порядка",
            font=("Segoe UI", 11),
            bg="#E7EDE2",
            fg=self.colors["text"]
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            hero_text,
            text="Управляйте магазином легко и с удовольствием.",
            font=("Segoe UI", 9),
            bg="#E7EDE2",
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(9, 0))

        decoration = tk.Frame(
            hero,
            bg="#E7EDE2",
            width=190
        )

        decoration.pack(
            side="right",
            fill="y",
            padx=20
        )

        tk.Label(
            decoration,
            text="❀",
            font=("Segoe UI", 75),
            bg="#E7EDE2",
            fg="#B97879"
        ).pack(expand=True)

        # Заголовок разделов

        tk.Label(
            page,
            text="Рабочее пространство",
            font=("Segoe UI", 18, "bold"),
            bg=self.colors["cream"],
            fg=self.colors["dark"]
        ).pack(anchor="w")

        tk.Label(
            page,
            text="Выберите раздел для продолжения работы",
            font=("Segoe UI", 10),
            bg=self.colors["cream"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(3, 16))

        # Карточки разделов

        cards_frame = tk.Frame(
            page,
            bg=self.colors["cream"]
        )

        cards_frame.pack(fill="both", expand=True)

        cards = [
            (
                "✿",
                "Каталог товаров",
                "Просмотр и управление ассортиментом",
                self.open_products,
                "#F5E3E2",
                "#B97879"
            ),
            (
                "❀",
                "Категории",
                "Группировка и организация товаров",
                self.open_categories,
                "#E8EBDD",
                "#718F76"
            ),
            (
                "♙",
                "Клиенты",
                "Контактная информация покупателей",
                self.open_clients,
                "#F8E8D8",
                "#B88C68"
            ),
            (
                "▤",
                "Заказы",
                "Создание и обработка заказов",
                self.open_orders,
                "#E5EBDD",
                "#426B50"
            ),
            (
                "▦",
                "Склад",
                "Остатки и движение товаров",
                self.open_stock,
                "#E8EBDD",
                "#718F76"
            ),
            (
                "♡",
                "Оплаты",
                "Учёт платежей и способов оплаты",
                self.open_payments,
                "#F5E3E2",
                "#B97879"
            )
        ]

        for index, card in enumerate(cards):

            icon, title, description, command, bg, accent = card

            row = index // 2
            column = index % 2

            cards_frame.grid_columnconfigure(
                column,
                weight=1,
                uniform="cards"
            )

            cards_frame.grid_rowconfigure(
                row,
                weight=1,
                uniform="rows"
            )

            card_frame = tk.Frame(
                cards_frame,
                bg=self.colors["white"],
                highlightbackground=self.colors["border"],
                highlightthickness=1
            )

            card_frame.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=(0, 12) if column == 0 else (12, 0),
                pady=7
            )

            icon_frame = tk.Frame(
                card_frame,
                bg=bg,
                width=48,
                height=48
            )

            icon_frame.pack(
                side="left",
                padx=15,
                pady=14
            )

            icon_frame.pack_propagate(False)

            tk.Label(
                icon_frame,
                text=icon,
                font=("Segoe UI", 23),
                bg=bg,
                fg=accent
            ).pack(expand=True)

            info = tk.Frame(
                card_frame,
                bg=self.colors["white"]
            )

            info.pack(
                side="left",
                fill="both",
                expand=True,
                pady=12
            )

            tk.Label(
                info,
                text=title,
                font=("Segoe UI", 11, "bold"),
                bg=self.colors["white"],
                fg=self.colors["dark"]
            ).pack(anchor="w")

            tk.Label(
                info,
                text=description,
                font=("Segoe UI", 8),
                bg=self.colors["white"],
                fg=self.colors["muted"],
                wraplength=210,
                justify="left"
            ).pack(anchor="w", pady=(4, 0))

            tk.Button(
                card_frame,
                text="›",
                command=command,
                font=("Segoe UI", 22),
                bg=self.colors["white"],
                fg=accent,
                relief="flat",
                bd=0,
                cursor="hand2"
            ).pack(side="right", padx=12)

        # Нижняя подпись

        tk.Label(
            page,
            text="FloraFable  •  Система управления цветочным магазином",
            font=("Segoe UI", 8),
            bg=self.colors["cream"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(12, 0))

    # -------------------------------
    # Переходы между разделами
    # -------------------------------

    def open_products(self):
        self.set_active_menu("Каталог товаров")
        self.clear_content()
        ProductsView(self.content)

    def open_categories(self):
        self.set_active_menu("Категории")
        self.clear_content()
        CategoriesView(self.content)

    def open_clients(self):
        self.set_active_menu("Клиенты")
        self.clear_content()
        ClientsView(self.content)

    def open_orders(self):
        self.set_active_menu("Заказы")
        self.clear_content()
        OrdersView(self.content)

    def open_stock(self):
        self.set_active_menu("Склад")
        self.clear_content()
        StockView(self.content)

    def open_payments(self):
        self.set_active_menu("Оплаты")
        self.clear_content()
        PaymentsView(self.content)
