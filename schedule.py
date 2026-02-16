import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class TVScheduleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Планирование эфира телеканала")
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
        file_menu.add_command(label="Новая сетка вещания")
        file_menu.add_command(label="Открыть...")
        file_menu.add_command(label="Сохранить")
        file_menu.add_separator()
        file_menu.add_command(label="Печать сетки")
        file_menu.add_command(label="Экспорт в Excel")
        file_menu.add_command(label="Экспорт в PDF")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        ref_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Справочники", menu=ref_menu)
        ref_menu.add_command(label="Программы")
        ref_menu.add_command(label="Категории программ")
        ref_menu.add_command(label="Рекламные блоки")
        ref_menu.add_command(label="Рекламодатели")
        ref_menu.add_command(label="Возрастные ограничения")
        ref_menu.add_command(label="Жанры")
        ref_menu.add_command(label="Целевая аудитория")
        ref_menu.add_command(label="Спонсоры")

        report_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Отчеты", menu=report_menu)
        report_menu.add_command(label="Сетка вещания")
        report_menu.add_command(label="Рекламные блоки")
        report_menu.add_command(label="Статистика эфира")
        report_menu.add_command(label="Рейтинги программ")
        report_menu.add_command(label="Анализ аудитории")
        report_menu.add_command(label="Доходы от рекламы")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        buttons = [
            ("Создать", "⊕"), ("Изменить", "✎"), ("Удалить", "✖"),
            ("Обновить", "↻"), ("Печать", "🖨"), ("Экспорт", "↗"),
            ("Утвердить", "✓"), ("Отклонить", "✗"), ("Анализ", "📊"),
            ("Настройки", "⚙"), ("Помощь", "❓")
        ]
        
        for text, icon in buttons:
            btn = ttk.Button(toolbar, text=f"{icon} {text}")
            btn.pack(side=tk.LEFT, padx=2)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        # Календарь и фильтры
        calendar_frame = ttk.LabelFrame(left_frame, text="Календарь")
        calendar_frame.pack(fill=tk.X, padx=5, pady=5)
        
        date_frame = ttk.Frame(calendar_frame)
        date_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Label(date_frame, text="Дата:").pack(side=tk.LEFT)
        ttk.Entry(date_frame, width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(date_frame, text="📅", width=3).pack(side=tk.LEFT)

        # Сетка программ
        schedule_frame = ttk.Frame(left_frame)
        schedule_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ('time', 'program', 'category', 'duration', 'rating', 'status')
        self.schedule_tree = ttk.Treeview(schedule_frame, columns=columns, show='headings')
        
        headings = {
            'time': 'Время',
            'program': 'Программа',
            'category': 'Категория', 
            'duration': 'Длительность',
            'rating': 'Рейтинг',
            'status': 'Статус'
        }
        
        for col, text in headings.items():
            self.schedule_tree.heading(col, text=text)
            self.schedule_tree.column(col, width=100)

        self.schedule_tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(schedule_frame, orient=tk.VERTICAL, command=self.schedule_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.schedule_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        notebook = ttk.Notebook(right_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        tabs = [
            ("Программа", ["Время", "Название", "Категория", "Длительность"]),
            ("Реклама", ["Время", "Рекламодатель", "Ролик", "Стоимость"]),
            ("Анонсы", ["Время", "Программа", "Длительность"]),
            ("Рейтинги", ["Время", "Программа", "Рейтинг", "Доля"]),
            ("Спонсоры", ["Спонсор", "Программа", "Тип", "Сумма"]),
            ("История", ["Дата", "Событие", "Пользователь", "Комментарий"])
        ]

        for tab_name, columns in tabs:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=tab_name)
            
            tree = ttk.Treeview(frame, columns=columns, show='headings')
            for col in columns:
                tree.heading(col, text=col)
            tree.pack(fill=tk.BOTH, expand=True, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = TVScheduleApp(root)
    root.mainloop()
