import tkinter as tk
import sys

class ScreenTakeover:
    def __init__(self):
        self.root = tk.Tk()
        self.configure_window()
        self.create_widgets()
        
    def configure_window(self):
        """Настройка окна: полноэкранный режим, поверх всех окон, черный фон."""
        self.root.title("System Override")
        self.root.configure(bg='black')
        
        # Убираем декорации окна (рамки, крестик)
        self.root.overrideredirect(True)
        
        # Разворачиваем на весь экран
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        
        # Держим окно поверх всех остальных (Topmost)
        self.root.attributes('-topmost', True)
        
        # Биндим клавиши для безопасного выхода (Safety Kill Switch)
        self.root.bind('<Escape>', self.safe_exit)
        self.root.bind('<Button-1>', self.safe_exit)

    def create_widgets(self):
        """Создание UI элементов."""
        # Главная надпись с эффектом "терминала"
        self.label = tk.Label(
            self.root, 
            text="R2D2 WAS HERE", 
            font=("Consolas", 80, "bold"), 
            fg="#00FF00",  # Hacker Green
            bg="black"
        )
        self.label.place(relx=0.5, rely=0.5, anchor="center")

        # Подсказка для выхода (чтобы не пугать пользователей)
        self.sub_label = tk.Label(
            self.root,
            text="[ SYSTEM COMPROMISED ]\nPress ESC to Reboot",
            font=("Consolas", 20),
            fg="white",
            bg="black"
        )
        self.sub_label.place(relx=0.5, rely=0.85, anchor="center")

    def safe_exit(self, event=None):
        """Безопасное закрытие приложения."""
        self.root.destroy()
        sys.exit()

    def run(self):
        """Запуск цикла событий."""
        self.root.mainloop()

if __name__ == "__main__":
    app = ScreenTakeover()
    app.run()