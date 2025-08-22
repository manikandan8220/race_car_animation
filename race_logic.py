import random


class RaceLogic:
    def __init__(self, app):
        self.app = app
        self.running = False

    def start_race(self, mode, interval):
        self.running = True
        self.mode = mode
        self.interval = interval
        self.animate()

    def animate(self):
        if not self.running or self.app.paused:
            return

        dx1, dx2 = self.get_speed()

        self.app.update_car(self.app.car1, dx1)
        self.app.update_car(self.app.car2, dx2)

        # Check finish
        if self.check_finish():
            self.running = False
            return

        self.app.root.after(self.interval, self.animate)

    def get_speed(self):
        if self.mode == "Slow":
            return (2, 3)
        elif self.mode == "Fast":
            return (8, 9)
        elif self.mode == "Random":
            return (random.randint(2, 10), random.randint(2, 10))
        return (3, 3)

    def check_finish(self):
        pos1 = self.app.get_car_pos(self.app.car1)
        pos2 = self.app.get_car_pos(self.app.car2)

        if pos1[2] >= 600:
            self.app.declare_winner("Red Car 🚗")
            return True
        elif pos2[2] >= 600:
            self.app.declare_winner("Blue Car 🚙")
            return True
        return False

    def resume(self):
        if self.running:
            self.animate()
