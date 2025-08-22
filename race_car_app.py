import tkinter as tk
from tkinter import ttk
from race_logic import RaceLogic


class RaceCarApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Race Car Animation")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # Race logic instance
        self.logic = RaceLogic(self)

        # === UI Components ===
        self.create_widgets()

        # State
        self.paused = False

    def create_widgets(self):
        # Top frame: Controls
        control_frame = tk.Frame(self.root, pady=10)
        control_frame.pack(side=tk.TOP, fill=tk.X)

        # Combobox speed mode
        tk.Label(control_frame, text="Race Mode:").pack(side=tk.LEFT, padx=5)
        self.mode_cb = ttk.Combobox(control_frame, values=["Slow", "Fast", "Random"], state="readonly")
        self.mode_cb.current(0)
        self.mode_cb.pack(side=tk.LEFT, padx=5)

        # Spinbox interval
        tk.Label(control_frame, text="Interval (ms):").pack(side=tk.LEFT, padx=5)
        self.interval_spin = tk.Spinbox(control_frame, from_=10, to=200, increment=10, width=5)
        self.interval_spin.delete(0, tk.END)
        self.interval_spin.insert(0, "50")
        self.interval_spin.pack(side=tk.LEFT, padx=5)

        # Start Button
        self.start_btn = tk.Button(control_frame, text="Start Race", command=self.start_race)
        self.start_btn.pack(side=tk.LEFT, padx=10)

        # Canvas
        self.canvas = tk.Canvas(self.root, width=600, height=300, bg="lightgray")
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)

        # Bind click for pause/resume
        self.canvas.bind("<Button-1>", self.toggle_pause)

        # Road background
        try:
            self.bg_img = tk.PhotoImage(file="assets/road.png")
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_img)
        except:
            self.canvas.create_rectangle(0, 0, 600, 300, fill="gray")

        # Cars
        self.car1 = self.canvas.create_rectangle(20, 80, 70, 120, fill="red")
        self.car2 = self.canvas.create_rectangle(20, 180, 70, 220, fill="blue")

        # Right frame: History
        history_frame = tk.Frame(self.root, padx=10, pady=10)
        history_frame.pack(side=tk.RIGHT, fill=tk.Y)

        tk.Label(history_frame, text="Race History").pack()

        self.scrollbar = tk.Scrollbar(history_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.history_list = tk.Listbox(history_frame, yscrollcommand=self.scrollbar.set, width=25, height=20)
        self.history_list.pack(side=tk.LEFT, fill=tk.Y)

        self.scrollbar.config(command=self.history_list.yview)

    def start_race(self):
        self.canvas.coords(self.car1, 20, 80, 70, 120)
        self.canvas.coords(self.car2, 20, 180, 70, 220)
        self.paused = False
        interval = int(self.interval_spin.get())
        mode = self.mode_cb.get()
        self.logic.start_race(mode, interval)

    def update_car(self, car, dx):
        self.canvas.move(car, dx, 0)

    def get_car_pos(self, car):
        return self.canvas.coords(car)

    def declare_winner(self, winner):
        self.history_list.insert(tk.END, f"Winner: {winner}")
        self.history_list.yview_moveto(1.0)  # auto scroll down

    def toggle_pause(self, event=None):
        self.paused = not self.paused
        if not self.paused:
            self.logic.resume()

    def run(self):
        self.root.mainloop()
