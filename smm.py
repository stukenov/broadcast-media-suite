import tkinter as tk
from tkinter import ttk, messagebox

class SMMManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Панель SMM менеджера")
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
        file_menu.add_command(label="Новая публикация")
        file_menu.add_command(label="Открыть...")
        file_menu.add_command(label="Сохранить")
        file_menu.add_separator()
        file_menu.add_command(label="Экспорт в Excel")
        file_menu.add_command(label="Экспорт в PDF")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        ref_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Справочники", menu=ref_menu)
        ref_menu.add_command(label="Соцсети")
        ref_menu.add_command(label="Типы контента")
        ref_menu.add_command(label="Хештеги")
        ref_menu.add_command(label="Целевая аудитория")
        ref_menu.add_command(label="Рекламные кампании")

        report_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Отчеты", menu=report_menu)
        report_menu.add_command(label="Статистика публикаций")
        report_menu.add_command(label="Анализ эффективности")
        report_menu.add_command(label="Активность аудитории")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=2)

        ttk.Button(toolbar, text="Создать").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Редактировать").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Удалить").pack(side=tk.LEFT, padx=2)
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=5, fill=tk.Y)
        ttk.Button(toolbar, text="Опубликовать").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Отложить").pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Архивировать").pack(side=tk.LEFT, padx=2)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        # Фильтры
        filter_frame = ttk.LabelFrame(left_frame, text="Фильтры", padding=5)
        filter_frame.pack(fill=tk.X, padx=5, pady=5)

        filters = [
            ("Соцсеть:", "combo"),
            ("Тип контента:", "combo"),
            ("Статус:", "combo"),
            ("Период:", "date"),
            ("Поиск:", "entry")
        ]

        social_networks = ["Instagram", "Facebook", "VK", "Telegram", "WhatsApp", "TikTok"]
        content_types = ["Пост", "Сторис", "Рилс", "Карусель", "Опрос"]
        statuses = ["Черновик", "На модерации", "Опубликовано", "Отложено", "Архив"]

        for label_text, field_type in filters:
            frame = ttk.Frame(filter_frame)
            frame.pack(fill=tk.X, pady=2)
            ttk.Label(frame, text=label_text, width=15).pack(side=tk.LEFT)
            
            if field_type == "combo":
                combo = ttk.Combobox(frame)
                if label_text == "Соцсеть:":
                    combo['values'] = social_networks
                elif label_text == "Тип контента:":
                    combo['values'] = content_types
                elif label_text == "Статус:":
                    combo['values'] = statuses
                combo.pack(side=tk.LEFT, fill=tk.X, expand=True)
            elif field_type == "date":
                ttk.Entry(frame, width=12).pack(side=tk.LEFT)
                ttk.Button(frame, text="📅", width=3).pack(side=tk.LEFT, padx=2)
            else:
                ttk.Entry(frame).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Список публикаций
        posts_frame = ttk.Frame(left_frame)
        posts_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ('date', 'social', 'type', 'status', 'engagement')
        self.posts_tree = ttk.Treeview(posts_frame, columns=columns, show='headings')
        
        headings = {
            'date': 'Дата',
            'social': 'Соцсеть',
            'type': 'Тип',
            'status': 'Статус',
            'engagement': 'Охват'
        }
        
        for col, text in headings.items():
            self.posts_tree.heading(col, text=text)
            self.posts_tree.column(col, width=100)

        # Демо-данные
        demo_data = [
            ("2024-01-20", "Instagram", "Рилс", "Опубликовано", "12.5K"),
            ("2024-01-19", "TikTok", "Видео", "Опубликовано", "8.3K"),
            ("2024-01-19", "WhatsApp", "Сторис", "Архив", "2.1K"),
            ("2024-01-18", "Instagram", "Карусель", "Опубликовано", "5.7K"),
            ("2024-01-18", "Telegram", "Пост", "На модерации", "-"),
            ("2024-01-17", "Facebook", "Опрос", "Отложено", "-"),
        ]

        for item in demo_data:
            self.posts_tree.insert('', tk.END, values=item)

        self.posts_tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(posts_frame, orient=tk.VERTICAL, command=self.posts_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.posts_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        # Детали публикации
        details_frame = ttk.LabelFrame(right_frame, text="Детали публикации", padding=5)
        details_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        fields = [
            ("Заголовок:", "entry"),
            ("Соцсеть:", "combo"),
            ("Тип контента:", "combo"),
            ("Дата публикации:", "date"),
            ("Текст:", "text"),
            ("Хештеги:", "entry"),
            ("Целевая аудитория:", "combo")
        ]

        social_networks = ["Instagram", "Facebook", "VK", "Telegram", "WhatsApp", "TikTok"]
        content_types = ["Пост", "Сторис", "Рилс", "Карусель", "Опрос"]
        target_audiences = ["Молодежь 18-24", "Взрослые 25-34", "Бизнес", "Семьи с детьми", "Студенты"]

        for label_text, field_type in fields:
            frame = ttk.Frame(details_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            ttk.Label(frame, text=label_text, width=20).pack(side=tk.LEFT)
            
            if field_type == "combo":
                combo = ttk.Combobox(frame)
                if label_text == "Соцсеть:":
                    combo['values'] = social_networks
                elif label_text == "Тип контента:":
                    combo['values'] = content_types
                elif label_text == "Целевая аудитория:":
                    combo['values'] = target_audiences
                combo.pack(side=tk.LEFT, fill=tk.X, expand=True)
            elif field_type == "date":
                date_frame = ttk.Frame(frame)
                date_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
                ttk.Entry(date_frame, width=12).pack(side=tk.LEFT)
                ttk.Button(date_frame, text="📅", width=3).pack(side=tk.LEFT, padx=2)
            elif field_type == "text":
                text = tk.Text(frame, height=5)
                text.insert('1.0', "Grand Opening of Our New Restaurant!\n\nFriends, we invite you to the grand opening of our new restaurant in the city center. First 100 guests receive a special gift! 🎁\n\nCome with your family!")
                text.pack(side=tk.LEFT, fill=tk.X, expand=True)
            else:
                entry = ttk.Entry(frame)
                if label_text == "Заголовок:":
                    entry.insert(0, "Grand Opening of Our New Restaurant")
                elif label_text == "Хештеги:":
                    entry.insert(0, "#Restaurant #GrandOpening #FoodLovers #NewPlace #Dining")
                entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Вкладки
        notebook = ttk.Notebook(details_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        tabs = [
            ("Медиафайлы", ["Название", "Тип", "Размер"]),
            ("Статистика", ["Показатель", "Значение", "Динамика"]),
            ("Комментарии", ["Дата", "Автор", "Текст", "Реакция"]),
            ("История", ["Дата", "Событие", "Пользователь", "Комментарий"])
        ]

        for tab_name, columns in tabs:
            frame = ttk.Frame(notebook)
            notebook.add(frame, text=tab_name)
            
            tree = ttk.Treeview(frame, columns=columns, show='headings')
            for col in columns:
                tree.heading(col, text=col)
            tree.pack(fill=tk.BOTH, expand=True, pady=5)

            # Демо-данные для каждой вкладки
            if tab_name == "Медиафайлы":
                media_data = [
                    ("ресторан_фасад.jpg", "Изображение", "2.4 MB"),
                    ("интерьер_зал.jpg", "Изображение", "1.8 MB"),
                    ("меню_превью.mp4", "Видео", "15.6 MB"),
                    ("шеф_повар.jpg", "Изображение", "1.2 MB")
                ]
                for item in media_data:
                    tree.insert('', tk.END, values=item)
            
            elif tab_name == "Статистика":
                stats_data = [
                    ("Охват", "12,547", "+24%"),
                    ("Лайки", "856", "+15%"),
                    ("Комментарии", "143", "+45%"),
                    ("Сохранения", "234", "+28%"),
                    ("Репосты", "167", "+37%")
                ]
                for item in stats_data:
                    tree.insert('', tk.END, values=item)
            
            elif tab_name == "Комментарии":
                comments_data = [
                    ("19.01.2024", "@user123", "We will definitely come! 😊", "❤️"),
                    ("19.01.2024", "@foodlover", "Can we book a table?", "👍"),
                    ("19.01.2024", "@city_life", "Beautiful interior!", "❤️"),
                    ("19.01.2024", "@foodie_user", "What cuisine will it be?", "👍")
                ]
                for item in comments_data:
                    tree.insert('', tk.END, values=item)
            
            elif tab_name == "История":
                history_data = [
                    ("20.01.2024 10:00", "Публикация создана", "manager_user", "Черновик поста"),
                    ("20.01.2024 11:30", "Редактирование", "manager_user", "Добавлены фото"),
                    ("20.01.2024 12:00", "На модерации", "supervisor_user", "Ожидает проверки"),
                    ("20.01.2024 12:30", "Опубликовано", "supervisor_user", "Одобрено")
                ]
                for item in history_data:
                    tree.insert('', tk.END, values=item)

if __name__ == "__main__":
    root = tk.Tk()
    app = SMMManagerApp(root)
    root.mainloop()
