import tkinter as tk
from datetime import datetime


class KeyloggerDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("Educational Keylogger Demo")
        self.root.geometry("700x450")

        self.logging = False

        title = tk.Label(
            root,
            text="Keystroke Monitoring Lab",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        info = tk.Label(
            root,
            text="Only keys typed inside the box below are recorded."
        )
        info.pack()

        self.text_box = tk.Text(
            root,
            width=75,
            height=12,
            font=("Arial", 12)
        )
        self.text_box.pack(pady=15)

        self.text_box.bind("<KeyPress>", self.record_key)

        self.status = tk.Label(
            root,
            text="Status: Stopped"
        )
        self.status.pack(pady=5)

        start_button = tk.Button(
            root,
            text="Start Logging",
            command=self.start_logging
        )
        start_button.pack(pady=5)

        stop_button = tk.Button(
            root,
            text="Stop Logging",
            command=self.stop_logging
        )
        stop_button.pack(pady=5)

        clear_button = tk.Button(
            root,
            text="Clear Text Box",
            command=self.clear_text
        )
        clear_button.pack(pady=5)

    def start_logging(self):
        self.logging = True
        self.status.config(text="Status: Recording")

        with open("key_log.txt", "a") as file:
            file.write(
                "\n--- Logging started: "
                + str(datetime.now())
                + " ---\n"
            )

    def stop_logging(self):
        self.logging = False
        self.status.config(text="Status: Stopped")

        with open("key_log.txt", "a") as file:
            file.write(
                "\n--- Logging stopped: "
                + str(datetime.now())
                + " ---\n"
            )

    def record_key(self, event):
        if not self.logging:
            return

        if event.keysym == "space":
            key = " "
        elif event.keysym == "Return":
            key = "\n"
        elif event.keysym == "BackSpace":
            key = "[BACKSPACE]"
        elif len(event.char) == 1:
            key = event.char
        else:
            key = f"[{event.keysym}]"

        with open("key_log.txt", "a") as file:
            file.write(key)

    def clear_text(self):
        self.text_box.delete("1.0", tk.END)


def main():
    root = tk.Tk()
    KeyloggerDemo(root)
    root.mainloop()


if __name__ == "__main__":
    main()
