import tkinter as tk
import threading

def show_overlay(text):
    def _show():
        root = tk.Tk()
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        root.attributes("-alpha", 0.95)

        screen_w = root.winfo_screenwidth()
        root.geometry(f"750x350+{screen_w-780}+40")

        frame = tk.Frame(root, bg="black")
        frame.pack(expand=True, fill="both")

        label = tk.Label(
            frame,
            text=text,
            bg="black",
            fg="white",
            font=("Consolas", 12),
            wraplength=720,
            justify="left",
            padx=15,
            pady=15
        )
        label.pack(expand=True, fill="both")

        # 🔑 ESC = CLOSE
        root.bind("<Escape>", lambda e: root.destroy())

        root.mainloop()

    threading.Thread(target=_show, daemon=True).start()
