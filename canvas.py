import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title('Canvas')
root.geometry('500x400')
root.resizable(False, False)

canvas = tk.Canvas(root, bg='white')
canvas.pack()

# canvas.create_rectangle((10,10,100,200), fill='gray')
# canvas.create_oval((110,110,200,250), fill='green')
# canvas.create_polygon((225,20,260,155,340,100), fill='blue')
# canvas.create_line((0,0,300,255), fill='red', width=5)

brush_width = 2
def draw(event):
    x = event.x
    y = event.y
    canvas.create_oval((x-brush_width, y-brush_width, x+brush_width, y+brush_width),fill='blue')

def start_drawing(event):
     
     x = event.x
     y = event.y
     canvas.create_oval((x-brush_width, y-brush_width, x+brush_width, y+brush_width),fill='blue')
     canvas.bind('<B1-Motion>', draw)
    
canvas.bind('<Button-1>', start_drawing)

# canvas.bind('<Motion>',draw)

root.mainloop()