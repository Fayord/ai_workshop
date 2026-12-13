import tkinter as tk

WIDTH = 700
HEIGHT = 420
BRUSH_WIDTH = 5
INK = "#6950a1"


def main():
    window = tk.Tk()
    window.title("Drawing Canvas")
    toolbar = tk.Frame(window, background="#eee8f7", padx=12, pady=6)
    toolbar.pack(fill="x")
    tk.Label(
        toolbar,
        text=f"Drag to draw on both sides  |  Brush width {BRUSH_WIDTH}",
        background="#eee8f7",
        foreground="#332744",
    ).pack(side="left")

    canvas = tk.Canvas(
        window, width=WIDTH, height=HEIGHT, background="#fffdfb", highlightthickness=0
    )
    canvas.pack()
    canvas.create_line(WIDTH / 2, 0, WIDTH / 2, HEIGHT, fill="#c2b2db", dash=(4, 4))
    last_position = None

    def clear(_event=None):
        canvas.delete("stroke")

    tk.Button(toolbar, text="Clear (C)", command=clear).pack(side="right")

    def begin(event):
        nonlocal last_position
        last_position = event.x, event.y

    def draw(event):
        nonlocal last_position
        if last_position is None:
            return
        x, y = last_position
        canvas.create_line(
            x, y, event.x, event.y, width=BRUSH_WIDTH, fill=INK, capstyle=tk.ROUND, tags="stroke"
        )
        canvas.create_line(
            WIDTH - x, y, WIDTH - event.x, event.y,
            width=BRUSH_WIDTH, fill=INK, capstyle=tk.ROUND, tags="stroke",
        )
        last_position = event.x, event.y

    canvas.bind("<Button-1>", begin)
    canvas.bind("<B1-Motion>", draw)
    window.bind("<KeyPress-c>", clear)
    window.bind("<KeyPress-C>", clear)
    window.mainloop()


if __name__ == "__main__":
    main()
