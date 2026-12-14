import tkinter

def close_window():
    #for i in range(len(start_grid)):
    #    print(start_grid[i])
    starting_screen.destroy()

starting_screen = tkinter.Tk()
starting_frame = tkinter.Frame(starting_screen)
button_exit = tkinter.Button(starting_frame, text="Выход", command=close_window)
button_game = tkinter.Button(starting_frame, text="Играть")
canvas = tkinter.Canvas(starting_screen,width=400,height=400,bg="black")
start_grid = [[0 for i in range(20)] for j in range(20)]

def base_window():
    #starting_screen.geometry("400x450")
    starting_screen.title("Жизнь")
    starting_frame.pack()
    button_exit.pack(side="left")
    button_game.pack(side="left")
    canvas.pack()
    canvas.bind("<Button-1>",left_click)
    canvas.bind("<Button-3>",right_click)
    starting_screen.mainloop()


def left_click(event):
    x = event.x//20
    y = event.y//20
    start_grid[x][y]=1
    x = x*20+1
    y = y*20+1
    canvas.create_rectangle(x,y,x+19,y+19,fill="white",outline="turquoise")

def right_click(event):
    x = event.x // 20
    y = event.y // 20
    start_grid[x][y] = 0
    x = x * 20 + 1
    y = y * 20 + 1
    canvas.create_rectangle(x, y, x + 19, y + 19, fill="black")
