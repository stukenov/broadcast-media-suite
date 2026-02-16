import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class ContractsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Договоры 1С")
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
        file_menu.add_command(label="Новый договор")
        file_menu.add_command(label="Открыть...")
        file_menu.add_command(label="Сохранить")
        file_menu.add_command(label="Сохранить как...")
        file_menu.add_separator()
        file_menu.add_command(label="Печать договора")
        file_menu.add_command(label="Экспорт в Excel")
        file_menu.add_command(label="Экспорт в PDF")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        ref_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Справочники", menu=ref_menu)
        ref_menu.add_command(label="Контрагенты")
        ref_menu.add_command(label="Организации")
        ref_menu.add_command(label="Подразделения")
        ref_menu.add_command(label="Сотрудники")
        ref_menu.add_command(label="Типы договоров")
        ref_menu.add_command(label="Статусы договоров")
        ref_menu.add_command(label="Валюты")
        
        report_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Отчеты", menu=report_menu)
        report_menu.add_command(label="Реестр договоров")
        report_menu.add_command(label="Договоры по контрагентам")
        report_menu.add_command(label="Просроченные договоры")
        report_menu.add_command(label="Договоры на согласовании")
        report_menu.add_command(label="Истекающие договоры")
        report_menu.add_command(label="Статистика по договорам")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        buttons = [
            ("Создать", "⊕"), ("Изменить", "✎"), ("Удалить", "✖"),
            ("Обновить", "↻"), ("Печать", "🖨"), ("Экспорт", "↗"),
            ("Согласовать", "✓"), ("Отклонить", "✗"), ("История", "⌚")
        ]
        
        for text, icon in buttons:
            btn = ttk.Button(toolbar, text=f"{icon} {text}")
            btn.pack(side=tk.LEFT, padx=2)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        filter_frame = ttk.LabelFrame(left_frame, text="Фильтры")
        filter_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Расширенные фильтры
        filters = [
            ("Период:", True),
            ("Организация:", False),
            ("Подразделение:", False),
            ("Контрагент:", False),
            ("Тип договора:", False),
            ("Статус:", False),
            ("Ответственный:", False),
            ("Сумма от:", True),
            ("Сумма до:", True)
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

        # Таблица договоров
        columns = ('number', 'date', 'contractor', 'type', 'sum', 'status', 'responsible', 'end_date')
        self.contracts_tree = ttk.Treeview(left_frame, columns=columns, show='headings')
        
        headings = {
            'number': 'Номер',
            'date': 'Дата',
            'contractor': 'Контрагент',
            'type': 'Тип',
            'sum': 'Сумма',
            'status': 'Статус',
            'responsible': 'Ответственный',
            'end_date': 'Срок действия'
        }
        
        for col, text in headings.items():
            self.contracts_tree.heading(col, text=text)
            self.contracts_tree.column(col, width=100)

        self.contracts_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Добавляем скролбар
        scrollbar = ttk.Scrollbar(left_frame, orient=tk.VERTICAL, command=self.contracts_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.contracts_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        details_frame = ttk.LabelFrame(right_frame, text="Детали договора")
        details_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        fields = [
            ("Номер договора:", "entry"),
            ("Дата:", "date"),
            ("Организация:", "combo"),
            ("Подразделение:", "combo"),
            ("Контрагент:", "combo"),
            ("Тип договора:", "combo"),
            ("Сумма:", "entry"),
            ("Валюта:", "combo"),
            ("НДС:", "entry"),
            ("Ответственный:", "combo"),
            ("Статус:", "combo"),
            ("Срок действия с:", "date"),
            ("Срок действия по:", "date"),
            ("Условия оплаты:", "text"),
            ("Предмет договора:", "text")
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

        notebook = ttk.Notebook(details_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        tabs = [
            ("Документы", ["Название", "Тип", "Дата", "Файл"]),
            ("История", ["Дата", "Событие", "Пользователь", "Комментарий"]),
            ("Согласование", ["Этап", "Согласующий", "Статус", "Дата", "Комментарий"]),
            ("Комментарии", ["Дата", "Автор", "Текст"]),
            ("Связанные договоры", ["Номер", "Тип связи", "Дата", "Контрагент"])
        ]

        for tab_name, columns in tabs:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=tab_name)
            
            tree = ttk.Treeview(frame, columns=columns, show='headings')
            for col in columns:
                tree.heading(col, text=col)
            tree.pack(fill=tk.BOTH, expand=True, pady=5)

        button_frame = ttk.Frame(details_frame)
        button_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(button_frame, text="Сохранить").pack(side=tk.RIGHT, padx=2)
        ttk.Button(button_frame, text="Отмена").pack(side=tk.RIGHT, padx=2)
        ttk.Button(button_frame, text="На согласование").pack(side=tk.RIGHT, padx=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = ContractsApp(root)
    root.mainloop()
