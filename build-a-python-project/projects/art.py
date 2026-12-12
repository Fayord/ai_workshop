import tkinter as tk

WIDTH = 700
HEIGHT = 420
BRUSH_WIDTH = 5
INK = "#6950a1"


def main():
    window = tk.Tk()
    window.title("Mirror canvas | Drag to draw, C to clear")
    canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, background="#fffdfb")
    canvas.pack()
    last_position = None

    def begin(event):
        nonlocal last_position
        last_position = event.x, event.y

    def draw(event):
        nonlocal last_position
        if last_position is None:
            return
        x, y = last_position
        canvas.create_line(x, y, event.x, event.y, width=BRUSH_WIDTH, fill=INK)
        canvas.create_line(
            WIDTH - x, y, WIDTH - event.x, event.y, width=BRUSH_WIDTH, fill=INK
        )
        last_position = event.x, event.y

    canvas.bind("<Button-1>", begin)
    canvas.bind("<B1-Motion>", draw)
    window.bind("<c>", lambda _event: canvas.delete("all"))
    window.mainloop()


if __name__ == "__main__":
    main()
