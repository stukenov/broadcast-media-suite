import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class MediaAssetsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Media Assets Manager")
        self.root.geometry("1400x800")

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
        file_menu.add_command(label="Новый медиа-актив")
        file_menu.add_command(label="Открыть...")
        file_menu.add_command(label="Сохранить")
        file_menu.add_separator()
        file_menu.add_command(label="Импорт")
        file_menu.add_command(label="Экспорт")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        ref_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Справочники", menu=ref_menu)
        ref_menu.add_command(label="Типы медиа")
        ref_menu.add_command(label="Форматы")
        ref_menu.add_command(label="Категории")
        ref_menu.add_command(label="Правообладатели")
        ref_menu.add_command(label="Теги")
        ref_menu.add_command(label="Статусы")
        
        report_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Отчеты", menu=report_menu)
        report_menu.add_command(label="Каталог медиа-активов")
        report_menu.add_command(label="Использование прав")
        report_menu.add_command(label="Статистика использования")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=2)

        ttk.Button(toolbar, text="Новый").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Открыть").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Сохранить").pack(side=tk.LEFT, padx=2)
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=5, fill=tk.Y)
        ttk.Button(toolbar, text="Импорт").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Экспорт").pack(side=tk.LEFT, padx=2)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        # Поиск
        search_frame = ttk.LabelFrame(left_frame, text="Поиск")
        search_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Entry(search_frame).pack(fill=tk.X, padx=5, pady=5)

        # Фильтры
        filter_frame = ttk.LabelFrame(left_frame, text="Фильтры")
        filter_frame.pack(fill=tk.X, padx=5, pady=5)
        
        filters = ["Тип медиа", "Формат", "Категория", "Правообладатель", "Статус"]
        for f in filters:
            frame = ttk.Frame(filter_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            ttk.Label(frame, text=f).pack(side=tk.LEFT)
            ttk.Combobox(frame).pack(side=tk.RIGHT, fill=tk.X, expand=True)

        # Список медиа-активов
        assets_frame = ttk.LabelFrame(left_frame, text="Медиа-активы")
        assets_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ('name', 'type', 'format', 'duration', 'status')
        self.assets_tree = ttk.Treeview(assets_frame, columns=columns, show='headings')
        
        headings = {
            'name': 'Название',
            'type': 'Тип',
            'format': 'Формат',
            'duration': 'Длительность',
            'status': 'Статус'
        }
        
        for col, text in headings.items():
            self.assets_tree.heading(col, text=text)
            self.assets_tree.column(col, width=100)

        self.assets_tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(assets_frame, orient=tk.VERTICAL, command=self.assets_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.assets_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        # Детали медиа-актива
        details_frame = ttk.LabelFrame(right_frame, text="Детали медиа-актива")
        details_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        fields = [
            ("Название", "entry"),
            ("Тип медиа", "combo"),
            ("Формат", "combo"),
            ("Длительность", "entry"),
            ("Правообладатель", "combo"),
            ("Дата создания", "date"),
            ("Срок прав", "date"),
            ("Статус", "combo"),
            ("Описание", "text"),
            ("Теги", "entry")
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
            ("Превью", ["Миниатюра"]),
            ("Метаданные", ["Параметр", "Значение"]),
            ("Использование", ["Дата", "Проект", "Тип использования"]),
            ("История", ["Дата", "Событие", "Пользователь", "Комментарий"]),
            ("Права", ["Тип права", "Территория", "Период", "Ограничения"])
        ]

        for tab_name, columns in tabs:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=tab_name)
            
            if tab_name == "Превью":
                preview_label = ttk.Label(frame, text="Предпросмотр медиа")
                preview_label.pack(expand=True)
            else:
                tree = ttk.Treeview(frame, columns=columns, show='headings')
                for col in columns:
                    tree.heading(col, text=col)
                tree.pack(fill=tk.BOTH, expand=True, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = MediaAssetsApp(root)
    root.mainloop()
