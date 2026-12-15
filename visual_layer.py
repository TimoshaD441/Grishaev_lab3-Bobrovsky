import tkinter
from game_logic import next_position
def close_window():
    # for i in range(len(start_grid)):
    #    print(start_grid[i])
    next_position(start_grid)
    # for i in range(len(start_grid)):
    #    print(start_grid[i])
    starting_screen.destroy()
def change_editing():
    global editing
    editing = not editing
editing = True #флаг редактирования
starting_screen = tkinter.Tk() #окно
starting_frame = tkinter.Frame(starting_screen) #фрейм для кнопок
#сами кнопки
button_exit = tkinter.Button(starting_frame, text="Выход", command=close_window)
button_game = tkinter.Button(starting_frame, text="Играть")
button_edit = tkinter.Button(starting_frame, text="Режим редактирования(вкл/выкл)", command = change_editing)
#канвас для самой игры
canvas = tkinter.Canvas(starting_screen,width=400,height=400,bg="black")
start_grid = [[0 for i in range(20)] for j in range(20)]


def base_window():
    #starting_screen.geometry("400x450")
    starting_screen.title("Жизнь")
    starting_frame.pack()
    button_game.pack(side="left")
    button_edit.pack(side="left")
    button_exit.pack(side="left")
    canvas.pack()
    canvas.bind("<Button-1>",left_click)
    canvas.bind("<Button-3>",right_click)
    starting_screen.mainloop()

def left_click(event):
    if editing == 1:
        x = event.x//20
        y = event.y//20
        start_grid[y][x]=1
        x = x*20+1
        y = y*20+1
        canvas.create_rectangle(x,y,x+19,y+19,fill="white",outline="turquoise")
    else:
        pass

def right_click(event):
    if editing == 1:
        x = event.x // 20
        y = event.y // 20
        start_grid[y][x] = 0
        x = x * 20 + 1
        y = y * 20 + 1
        canvas.create_rectangle(x, y, x + 19, y + 19, fill="black")
    else:
        pass

