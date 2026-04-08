import tkinter as tk
import time

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Smart Traffic Deadlock Simulation")
root.geometry("1000x650")
root.configure(bg="#1E272E")

canvas = tk.Canvas(root, width=1000, height=450, bg="#2F3640", highlightthickness=0)
canvas.pack(pady=20)

status = tk.Label(root, text="", font=("Arial", 15, "bold"),
                  bg="#1E272E", fg="white")
status.pack(pady=10)

# ---------------- DRAW ROADS ----------------
roads = {
    "A": (100, 180),
    "B": (400, 180),
    "C": (700, 180)
}

for name, (x, y) in roads.items():
    canvas.create_rectangle(x, y, x+200, y+80, fill="#718093")
    canvas.create_text(x+100, y-15, text=f"Road {name}",
                       fill="white", font=("Arial", 13, "bold"))

# ---------------- CAR DRAW FUNCTION ----------------
def draw_car(x, y, color, label):
    body = canvas.create_rectangle(x, y, x+120, y+50,
                                   fill=color, outline="black", width=2)
    roof = canvas.create_rectangle(x+20, y-20, x+100, y+20,
                                   fill=color, outline="black", width=2)
    wheel1 = canvas.create_oval(x+15, y+45, x+35, y+65, fill="black")
    wheel2 = canvas.create_oval(x+85, y+45, x+105, y+65, fill="black")
    text = canvas.create_text(x+60, y+15,
                              text=label, fill="white",
                              font=("Arial", 10, "bold"))
    return [body, roof, wheel1, wheel2, text]

carA = draw_car(130, 200, "#E84118", "Car A")
carB = draw_car(430, 200, "#00A8FF", "Car B")

# ---------------- ANIMATION FUNCTION ----------------
def animate_move(car, target_x, target_y):
    for _ in range(60):
        for part in car:
            canvas.move(part,
                        (target_x - canvas.coords(car[0])[0]) / 60,
                        (target_y - canvas.coords(car[0])[1]) / 60)
        root.update()
        time.sleep(0.01)

# ---------------- SIMULATION STEPS ----------------
step = 0

def next_step():
    global step

    if step == 0:
        status.config(text="Step 1: Car A on Road A → wants Road B")
    elif step == 1:
        status.config(text="Step 2: Car B on Road B → wants Road A")
    elif step == 2:
        status.config(text="Step 3: Road C is free but no one changes lane")
    elif step == 3:
        status.config(text="Step 4: Circular Wait → DEADLOCK DETECTED 🚨",
                      fg="red")
    elif step == 4:
        status.config(text="Step 5: System detects deadlock",
                      fg="orange")
    elif step == 5:
        status.config(text="Step 6: Controller moves Car B to Road C",
                      fg="yellow")
        animate_move(carB, 900, 200)
    elif step == 6:
        status.config(text="Step 7: Car A moves to Road B",
                      fg="lightgreen")
        animate_move(carA, 600, 200)
    elif step == 7:
        status.config(text="Step 8: Car B moves to Road A",
                      fg="cyan")
        animate_move(carB, 20, 200)
    elif step == 8:
        status.config(text="✅ Traffic Cleared! Deadlock Resolved Successfully.",
                      fg="white")
    else:
        return

    step += 1

# ---------------- BUTTON ----------------
tk.Button(root,
          text="Next Step",
          font=("Arial", 16),
          bg="#44BD32",
          fg="white",
          command=next_step).pack(pady=20)

status.config(text="Initial State:\nCar A on Road A | Car B on Road B | Road C is free")

root.mainloop()
