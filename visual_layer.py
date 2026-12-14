import tkinter

def close_window():
    starting_screen.destroy()

starting_screen = tkinter.Tk()
starting_screen.geometry("400x400")
starting_screen.title("Жизнь")
starting_frame = tkinter.Frame(starting_screen)
button_exit = tkinter.Button(starting_frame, text="Выход", command=close_window)
button_game = tkinter.Button(starting_frame, text="Играть")
def base_window():
    starting_frame.pack()
    button_exit.pack(side="left")
    button_game.pack(side="left")
    canvas = tkinter.Canvas(starting_screen,width=400,height=400,bg="black")
    canvas.pack()
    starting_screen.mainloop()

