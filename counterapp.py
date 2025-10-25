import tkinter as tk

class CounterApp:
    def __init__(self, master):
        self.master = master
        master.title("Counter App")
        master.geometry("250x150")

        self.count = 0
        self.label = tk.Label(master, text="Count: 0", font=("Arial", 16))
        self.label.pack(pady=20)

        self.button = tk.Button(master, text="Click Me!", command=self.increase, font=("Arial", 14))
        self.button.pack()

    def increase(self):
        self.count += 1
        self.label.config(text=f"Count: {self.count}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CounterApp(root)
    root.mainloop()
