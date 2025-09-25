import tkinter as tk
from utils import fetch_github_status

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Demo UI Project")
        self.geometry("350x200")

        # First screen
        self.label = tk.Label(self, text="Hello, world!", font=("Arial", 14))
        self.label.pack(pady=10)

        self.status_button = tk.Button(self, text="Check GitHub", command=self.show_status)
        self.status_button.pack(pady=5)

        self.next_button = tk.Button(self, text="Next", command=self.next_screen)
        self.next_button.pack(pady=5)

    def show_status(self):
        code = fetch_github_status()
        tk.messagebox.showinfo("GitHub Status", f"GitHub returned status code {code}")

    def next_screen(self):
        # Clear the window
        for widget in self.winfo_children():
            widget.destroy()

        # Second screen
        tk.Label(self, text="You made it to the next screen!", font=("Arial", 14)).pack(pady=20)
        tk.Button(self, text="Quit", command=self.destroy).pack()

if __name__ == "__main__":
    # Needed for messagebox
    import tkinter.messagebox
    app = App()
    app.mainloop()
