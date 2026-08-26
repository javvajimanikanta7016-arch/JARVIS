import tkinter as tk


class JarvisApp:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("JARVIS")

        self.root.geometry("900x600")

        self.root.minsize(700, 500)

        self.create_ui()

    def create_ui(self):

        # -------------------------
        # Main container
        # -------------------------

        self.main_frame = tk.Frame(
            self.root
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # -------------------------
        # Title
        # -------------------------

        self.title_label = tk.Label(
            self.main_frame,
            text="JARVIS",
            font=("Segoe UI", 28)
        )

        self.title_label.pack(
            pady=30
        )

        # -------------------------
        # Status
        # -------------------------

        self.status_label = tk.Label(
            self.main_frame,
            text="Ready",
            font=("Segoe UI", 12)
        )

        self.status_label.pack(
            pady=10
        )

        # -------------------------
        # Chat area
        # -------------------------

        self.chat_box = tk.Text(
            self.main_frame,
            font=("Segoe UI", 12),
            state="disabled"
        )

        self.chat_box.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        # -------------------------
        # Input
        # -------------------------

        self.input_box = tk.Entry(
            self.main_frame,
            font=("Segoe UI", 13)
        )

        self.input_box.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.input_box.bind(
            "<Return>",
            self.send_message
        )

        # -------------------------
        # Send button
        # -------------------------

        self.send_button = tk.Button(
            self.main_frame,
            text="Send",
            command=self.send_message
        )

        self.send_button.pack(
            pady=15
        )

    def send_message(self, event=None):

        message = self.input_box.get().strip()

        if not message:
            return

        self.add_message(
            "You",
            message
        )

        self.input_box.delete(
            0,
            tk.END
        )

        # Temporary response

        self.add_message(
            "Jarvis",
            "Hello! The UI is working."
        )

    def add_message(
        self,
        sender,
        message
    ):

        self.chat_box.config(
            state="normal"
        )

        self.chat_box.insert(
            tk.END,
            f"{sender}: {message}\n\n"
        )

        self.chat_box.config(
            state="disabled"
        )

        self.chat_box.see(
            tk.END
        )

    def run(self):

        self.root.mainloop()


if __name__ == "__main__":

    app = JarvisApp()

    app.run()