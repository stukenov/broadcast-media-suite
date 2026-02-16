import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class ApprovalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Согласование документов 1С")
        self.root.geometry("1200x800")

        self.create_menu()
        self.create_toolbar()

        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.create_left_panel(main_container)
        self.create_right_panel(main_container)

    def create_menu(self):
        self.menu_bar = tk.Menu(self.root)
        self.root.config(menu=self.menu_bar)

        file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Новый документ")
        file_menu.add_command(label="Открыть...")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        approval_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Согласование", menu=approval_menu)
        approval_menu.add_command(label="Согласовать")
        approval_menu.add_command(label="Отклонить")
        approval_menu.add_command(label="Делегировать")
        approval_menu.add_separator()
        approval_menu.add_command(label="История согласования")

        ref_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Справочники", menu=ref_menu)
        ref_menu.add_command(label="Маршруты согласования")
        ref_menu.add_command(label="Группы согласования")
        ref_menu.add_command(label="Делегирование")

        report_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Отчеты", menu=report_menu)
        report_menu.add_command(label="Документы на согласовании")
        report_menu.add_command(label="Просроченные согласования")
        report_menu.add_command(label="Статистика согласований")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        buttons = [
            ("Согласовать", "✓"), ("Отклонить", "✗"), 
            ("Делегировать", "↗"), ("Обновить", "↻"),
            ("История", "⌚"), ("Печать", "🖨")
        ]
        
        for text, icon in buttons:
            btn = ttk.Button(toolbar, text=f"{icon} {text}")
            btn.pack(side=tk.LEFT, padx=2)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        # Фильтры
        filter_frame = ttk.LabelFrame(left_frame, text="Фильтры")
        filter_frame.pack(fill=tk.X, padx=5, pady=5)

        filters = [
            ("Период:", True),
            ("Тип документа:", False),
            ("Статус:", False),
            ("Инициатор:", False),
            ("Срочность:", False)
        ]

        for label, is_entry in filters:
            frame = ttk.Frame(filter_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            ttk.Label(frame, text=label).pack(side=tk.LEFT)
            if is_entry:
                ttk.Entry(frame, width=15).pack(side=tk.LEFT, padx=2)
            else:
                ttk.Combobox(frame, width=30).pack(side=tk.LEFT, padx=2, fill=tk.X)

        # Поиск
        search_frame = ttk.Frame(left_frame)
        search_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Label(search_frame, text="🔍").pack(side=tk.LEFT)
        ttk.Entry(search_frame).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        # Таблица документов
        columns = ('doc_type', 'number', 'date', 'description', 'initiator', 'status', 'deadline')
        self.docs_tree = ttk.Treeview(left_frame, columns=columns, show='headings')
        
        headings = {
            'doc_type': 'Тип документа',
            'number': 'Номер',
            'date': 'Дата',
            'description': 'Описание',
            'initiator': 'Инициатор',
            'status': 'Статус',
            'deadline': 'Срок'
        }
        
        for col, text in headings.items():
            self.docs_tree.heading(col, text=text)
            self.docs_tree.column(col, width=100)

        self.docs_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.docs_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.docs_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        # Детали документа
        details_frame = ttk.LabelFrame(right_frame, text="Информация о документе")
        details_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        fields = [
            ("Тип документа:", "combo"),
            ("Номер:", "entry"),
            ("Дата:", "date"),
            ("Инициатор:", "combo"),
            ("Срок согласования:", "date"),
            ("Срочность:", "combo"),
            ("Описание:", "text"),
            ("Комментарий:", "text")
        ]

        for label_text, field_type in fields:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            ttk.Label(frame, text=label_text, width=20).pack(side=tk.LEFT)
            
            if field_type == "combo":
                ttk.Combobox(frame).pack(side=tk.LEFT, fill=tk.X, expand=True)
            elif field_type == "date":
                date_frame = ttk.Frame(frame)
                date_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
                ttk.Entry(date_frame, width=12).pack(side=tk.LEFT)
                ttk.Button(date_frame, text="📅", width=3).pack(side=tk.LEFT, padx=2)
            elif field_type == "text":
                text = tk.Text(frame, height=3)
                text.pack(side=tk.LEFT, fill=tk.X, expand=True)
            else:
                ttk.Entry(frame).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Вкладки
        notebook = ttk.Notebook(details_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        tabs = [
            ("Маршрут согласования", ["Этап", "Согласующий", "Статус", "Срок", "Комментарий"]),
            ("Вложения", ["Название", "Тип", "Размер", "Дата"]),
            ("История", ["Дата", "Событие", "Пользователь", "Комментарий"]),
            ("Делегирование", ["От кого", "Кому", "Период", "Статус"])
        ]

        for tab_name, columns in tabs:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=tab_name)
            
            tree = ttk.Treeview(frame, columns=columns, show='headings')
            for col in columns:
                tree.heading(col, text=col)
            tree.pack(fill=tk.BOTH, expand=True, pady=5)

        # Кнопки
        button_frame = ttk.Frame(details_frame)
        button_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(button_frame, text="Согласовать").pack(side=tk.RIGHT, padx=2)
        ttk.Button(button_frame, text="Отклонить").pack(side=tk.RIGHT, padx=2)
        ttk.Button(button_frame, text="Делегировать").pack(side=tk.RIGHT, padx=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = ApprovalApp(root)
    root.mainloop()
