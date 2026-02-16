import tkinter as tk
from tkinter import ttk, messagebox

class VideoEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Панель видеоредактора")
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
        file_menu.add_command(label="Новый проект")
        file_menu.add_command(label="Открыть проект...")
        file_menu.add_command(label="Сохранить")
        file_menu.add_command(label="Сохранить как...")
        file_menu.add_separator()
        file_menu.add_command(label="Импорт медиа...")
        file_menu.add_command(label="Экспорт видео...")
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)

        edit_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Правка", menu=edit_menu)
        edit_menu.add_command(label="Отменить")
        edit_menu.add_command(label="Повторить")
        edit_menu.add_separator()
        edit_menu.add_command(label="Вырезать")
        edit_menu.add_command(label="Копировать")
        edit_menu.add_command(label="Вставить")
        edit_menu.add_command(label="Удалить")

        view_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Вид", menu=view_menu)
        view_menu.add_command(label="Медиабраузер")
        view_menu.add_command(label="Таймлайн")
        view_menu.add_command(label="Эффекты")
        view_menu.add_command(label="Аудиомикшер")

    def create_toolbar(self):
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=2)

        tools = [
            ("⏮", "К началу"),
            ("⏪", "Назад"),
            ("⏯", "Воспроизвести/Пауза"),
            ("⏩", "Вперед"),
            ("⏭", "К концу"),
            ("|", "Разделить"),
            ("✂", "Обрезать"),
            ("🔊", "Звук"),
            ("⚡", "Эффекты")
        ]

        for symbol, tooltip in tools:
            btn = ttk.Button(toolbar, text=symbol)
            btn.pack(side=tk.LEFT, padx=2)
            CreateToolTip(btn, tooltip)

    def create_left_panel(self, container):
        left_frame = ttk.Frame(container)
        container.add(left_frame)

        # Медиабраузер
        browser_frame = ttk.LabelFrame(left_frame, text="Медиабраузер", padding=5)
        browser_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ('name', 'duration', 'type', 'size')
        self.media_tree = ttk.Treeview(browser_frame, columns=columns, show='headings')
        
        headings = {
            'name': 'Название',
            'duration': 'Длительность',
            'type': 'Тип',
            'size': 'Размер'
        }
        
        for col, text in headings.items():
            self.media_tree.heading(col, text=text)
            self.media_tree.column(col, width=100)

        self.media_tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(browser_frame, orient=tk.VERTICAL, command=self.media_tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.media_tree.configure(yscrollcommand=scrollbar.set)

    def create_right_panel(self, container):
        right_frame = ttk.Frame(container)
        container.add(right_frame)

        # Предпросмотр
        preview_frame = ttk.LabelFrame(right_frame, text="Предпросмотр", padding=5)
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        preview_canvas = tk.Canvas(preview_frame, bg='black')
        preview_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Таймлайн
        timeline_frame = ttk.LabelFrame(right_frame, text="Таймлайн", padding=5)
        timeline_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        timeline_canvas = tk.Canvas(timeline_frame, height=150, bg='#2b2b2b')
        timeline_canvas.pack(fill=tk.X, expand=True, padx=5, pady=5)

        # Свойства клипа
        properties_frame = ttk.LabelFrame(right_frame, text="Свойства", padding=5)
        properties_frame.pack(fill=tk.X, padx=5, pady=5)

        properties = [
            ("Позиция:", "00:00:00.000"),
            ("Длительность:", "00:00:00.000"),
            ("Масштаб:", "100%"),
            ("Громкость:", "0 dB")
        ]

        for label_text, value in properties:
            frame = ttk.Frame(properties_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            ttk.Label(frame, text=label_text, width=15).pack(side=tk.LEFT)
            ttk.Entry(frame, width=15).pack(side=tk.LEFT)

class CreateToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)
        self.tooltip = None

    def enter(self, event=None):
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 25
        y += self.widget.winfo_rooty() + 20
        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        label = ttk.Label(self.tooltip, text=self.text, background="#ffffe0", relief="solid", borderwidth=1)
        label.pack()

    def leave(self, event=None):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoEditorApp(root)
    root.mainloop()
