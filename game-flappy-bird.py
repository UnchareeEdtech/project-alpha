"""
เกม Flappy Bird แบบง่ายด้วย tkinter
"""

import tkinter as tk
import random

WIDTH = 400
HEIGHT = 600
GRAVITY = 2
JUMP = -25
PIPE_SPEED = 5
PIPE_GAP = 150

class FlappyBird:
    def __init__(self, master):
        self.master = master
        master.title("Flappy Bird (Simple)")
        self.canvas = tk.Canvas(master, width=WIDTH, height=HEIGHT, bg="skyblue")
        self.canvas.pack()
        self.bird = self.canvas.create_oval(50, HEIGHT//2-20, 90, HEIGHT//2+20, fill="yellow")
        self.bird_y = HEIGHT//2
        self.bird_vel = 0
        self.pipes = []
        self.score = 0
        self.score_text = self.canvas.create_text(WIDTH//2, 50, text="Score: 0", font=("Arial", 24), fill="white")
        self.game_over = False
        self.master.bind("<space>", self.flap)
        self.spawn_pipe()
        self.update()

    def flap(self, event):
        if not self.game_over:
            self.bird_vel = JUMP
        else:
            self.restart()

    def spawn_pipe(self):
        gap_y = random.randint(100, HEIGHT-200)
        top = self.canvas.create_rectangle(WIDTH, 0, WIDTH+60, gap_y, fill="green")
        bottom = self.canvas.create_rectangle(WIDTH, gap_y+PIPE_GAP, WIDTH+60, HEIGHT, fill="green")
        self.pipes.append((top, bottom))

    def update(self):
        if self.game_over:
            return
        # Bird physics
        self.bird_vel += GRAVITY
        self.bird_y += self.bird_vel
        self.canvas.coords(self.bird, 50, self.bird_y-20, 90, self.bird_y+20)
        # Move pipes
        for top, bottom in self.pipes:
            self.canvas.move(top, -PIPE_SPEED, 0)
            self.canvas.move(bottom, -PIPE_SPEED, 0)
        # Remove pipes out of screen
        if self.pipes and self.canvas.coords(self.pipes[0][0])[2] < 0:
            self.canvas.delete(self.pipes[0][0])
            self.canvas.delete(self.pipes[0][1])
            self.pipes.pop(0)
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
        # Add new pipe
        if self.pipes and self.canvas.coords(self.pipes[-1][0])[0] < WIDTH-200:
            self.spawn_pipe()
        # Collision
        if self.bird_y-20 < 0 or self.bird_y+20 > HEIGHT:
            self.end_game()
            return
        for top, bottom in self.pipes:
            if self.check_collision(top) or self.check_collision(bottom):
                self.end_game()
                return
        self.master.after(20, self.update)

    def check_collision(self, pipe):
        bird_coords = self.canvas.coords(self.bird)
        pipe_coords = self.canvas.coords(pipe)
        overlap = not (bird_coords[2] < pipe_coords[0] or bird_coords[0] > pipe_coords[2] or
                       bird_coords[3] < pipe_coords[1] or bird_coords[1] > pipe_coords[3])
        return overlap

    def end_game(self):
        self.game_over = True
        self.canvas.create_text(WIDTH//2, HEIGHT//2, text="Game Over\nPress Space to Restart", font=("Arial", 24), fill="red")

    def restart(self):
        self.canvas.delete("all")
        self.bird = self.canvas.create_oval(50, HEIGHT//2-20, 90, HEIGHT//2+20, fill="yellow")
        self.bird_y = HEIGHT//2
        self.bird_vel = 0
        self.pipes = []
        self.score = 0
        self.score_text = self.canvas.create_text(WIDTH//2, 50, text="Score: 0", font=("Arial", 24), fill="white")
        self.game_over = False
        self.spawn_pipe()
        self.update()


if __name__ == "__main__":
    root = tk.Tk()
    game = FlappyBird(root)
    root.mainloop()
