from tkinter import *

window = Tk()
window.geometry('300x400')
window.config(bg = 'black')

e= Entry(window,bg = 'Grey',width = 42 , borderwidth = 5)
e.place(x = 0 , y =0)

#button
# to take input we clear function
def click(num):
    result = e.get()
    e.delete(10,END)
    e.insert(0,str(result)+str(num))
b=Button(window, bg ="Light green" ,text = '1', width = 12 , command = lambda:click(1))
b.place(x = 10, y = 60)
b=Button(window,bg ="Light green" , text = '2', width = 12 , command = lambda:click(2))
b.place(x = 80, y = 60)
b=Button(window,bg ="Light green" , text = '3', width = 12 , command = lambda:click(3))
b.place(x = 170, y = 60)
b=Button(window,bg ="Light green" , text = '4', width = 12 , command = lambda:click(4))
b.place(x = 10, y = 120)
b=Button(window,bg ="Light green" , text = '5', width = 12 , command = lambda:click(5))
b.place(x = 80, y = 120)
b=Button(window,bg ="Light green" , text = '6', width = 12 , command = lambda:click(6))
b.place(x = 170, y = 120)
b=Button(window, bg ="Light green" ,text = '7', width = 12 , command = lambda:click(7))
b.place(x = 10, y = 180)
b=Button(window,bg ="Light green" , text = '8', width = 12 , command = lambda:click(8))
b.place(x = 80, y = 180)
b=Button(window, bg ="Light green" ,text = '9', width = 12 , command = lambda:click(9))
b.place(x = 170, y = 180)
b=Button(window,bg ="Light green" , text = '0', width = 12 , command = lambda:click(0))
b.place(x = 10, y = 240)
# operation
def add():
    n1= e.get()
    global math
    math = "Addition"
    global i
    i = int(n1)
    e.delete(0,END)
b=Button(window,bg ="Light Blue" , text = '+', width = 12 , command = add)
b.place(x = 80, y = 240)

def sub():
    n1= e.get()
    global math
    math = "Substraction"
    global i
    i = int(n1)
    e.delete(0,END)
b=Button(window,bg ="Light Blue" , text = '-', width = 12 , command = sub)
b.place(x = 170, y = 240)

def mult():
    n1= e.get()
    global math
    math = "Multiplication"
    global i
    i = int(n1)
    e.delete(0,END)
b=Button(window,bg ="Light Blue" , text = '*', width = 12 , command = mult)
b.place(x = 10, y = 300)

def div():
    n1= e.get()
    global math
    math = "Division"
    global i
    i = int(n1)
    e.delete(0,END)
b=Button(window,bg ="Light Blue" , text = '/' , width = 12 , command = div)
b.place(x = 80, y = 300)

def equal():
    n2 = e.get()
    e.delete(0,END)
    if math == "Addition":
        e.insert(0,i + int(n2))
    elif math == "Substraction":
        e.insert(0,i - int(n2))
    elif math == "Multiplication":
        e.insert(0,i * int(n2))
    elif math == "Division":
        e.insert(0,i / int(n2))

b = Button(window,bg ="Red" ,text = '=', width = 12, command = equal)
b.place(x = 170 , y = 300)

def clear():
    e.delete(0,END)

b = Button(window,bg ="Yellow" , text = "Clear", width = 12, command = clear)
b.place(x=10, y = 350)


mainloop()

