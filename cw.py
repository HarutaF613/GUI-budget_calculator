from tkinter import *
from tkinter import messagebox
import time

cv = Tk()
cv.geometry("500x500")
cv.title("Budget Calculator")

budget = 0
phase = 1

t_4 = Label(cv,text="Balance : ", font=('calibri', 20, 'bold'))
t_4.place(x=135,y=430 , height=30)

v_1 = StringVar()
t_1 = Label(cv, text="Input your budget : ", font=('calibri', 20, 'bold'))
t_1.place(x=135,y=15)
q_1 = Entry(cv,textvariable=v_1)
q_1.place(x=360 ,y=25 , height=30)

def c_1():
    global budget, phase, t_1,t_4
    inp = str(v_1.get())
    if inp == "":
        messagebox.showinfo(title="Error", message="Please fill in the value before submitting")
    else:
        budget = int(inp)
        print("Budget : ${}".format(budget))
        phase = 2
        print("Phase : {}".format(phase))
        tex = "Budget : ${}".format(budget)
        t_1.config(text = tex)
        print("Debug : Product Check \n {}".format(products))
        tex = "Balance : ${}".format(budget)
        t_4.config(text = tex)

b_1 = Button(text="Answer",command=c_1).place(x=400, y=65, height=30)

#----------------------------------------------------

S_2 = Scrollbar(cv)
S_2.place(x=5,y=50)
L_2 = Listbox(cv,yscrollcommand=S_2.set)
L_2.insert(END,"Product / Price list")
L_2.pack(side="left",fill=Y)
S_2.config(command=L_2.yview)

t_2 = Label(cv, text="Input new Product : ", font=('calibri', 20, 'bold'))
t_2.place(x=135,y=350)

v_2 = StringVar()
q_2 = Entry(cv,textvariable=v_2)
q_2.place(x=360 ,y=360 , height=30)

t_3 = Label(cv, text="Price : ", font=('calibri', 20, 'bold'))
t_3.place(x=285,y=390)

v_3 = StringVar()
q_3 = Entry(cv,textvariable=v_3)
q_3.place(x=360 ,y=400 , height=30)

products = []

def c_2():
    global v_2,v_3,L_2,budget,products,s_4

    inp_2 = str(v_2.get())
    inp_3 = int(v_3.get())

    if phase == 1:
        messagebox.showinfo(title="Error", message="Choose a budget first")
    else:
        if inp_3 < budget:
            if str(inp_2) != "" and str(inp_3) != "":
                products.append(inp_3)
                sum = 0
                for product in products:
                    sum += int(product)
                
                if sum > budget:
                    products.pop(inp_3)
                    messagebox.showinfo(title="Error", message="It will be over the budget!")
                else:
                    print("Debug : Product added \n {}".format(products))
                    tex = "{} : ${}".format(inp_2,str(inp_3))
                    L_2.insert(END,tex)
                    L_2.pack(side="left",fill=Y)
                    S_2.config(command=L_2.yview)
                    tex = "Budget : ${}".format(budget-sum)
                    t_4.config(text=tex)
        else:
            print("Debug : Input over the budget")
            messagebox.showinfo(title="Error", message="Input is over the budget")

b_2 = Button(text="Answer",command=c_2).place(x=400, y=450, height=30)


cv.mainloop()