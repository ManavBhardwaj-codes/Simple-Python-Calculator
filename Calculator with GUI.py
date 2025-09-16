from tkinter import *
import math
window=Tk()
window.config(background="grey")
window.title("Calculator")
window.state("zoomed")
label=Label(window,bg="white",fg="black",height=8,width=40,font=("Comic Sans MS",13,"bold italic"))
label.place(x=605,y=0)
class number_button:
    def __init__(self,number,x,y):
        self.number=number
        self.x=x
        self.y=y
    def button_function(self):
        label.config(text=str(label.cget("text"))+str(self.number))
    def button_making(self):
        button=Button(window,text=self.number,fg="black",bg="pink",command=self.button_function,font=20,width=10,height=3)
        button.place(x=self.x,y=self.y)
def addition_function():
    if label.cget("text")!="":
        label.config(text=str(label.cget("text"))+"+")
    else:
        print("Enter number first.")

def multiplication_function():
     if label.cget("text")!="":
        label.config(text=str(label.cget("text"))+"*")
     else:
         print("Enter number first.")

def Division_function():
    if label.cget("text")!="":
        label.config(text=str(label.cget("text"))+"/")
    else:
         print("Enter number first.")

def Subtraction_function():
    if label.cget("text")!="":
        label.config(text=str(label.cget("text"))+"-")
    else:
         print("Enter number first.")

def Equals_function():
    # eval() method.
    if label.cget("text")=="":
        print("Enter a calculation first!")
    num=[]
    
    for char in label.cget("text"):
        num.append(char)
    
    calculation="".join(num)
    result=eval(calculation)
    label.config(text=round(result,2))
    # Manual parser attempt.(only works for 2 numbers!)
    """num_Array=["0","1","2","3","4","5","6","7","8","9"]"""
    """operations=["+","*","/","-"]"""
    """for i in range(len(label.cget("text"))):
        if (label.cget("text")[i]) in num_Array:
            num.append(int(label.cget("text")[i]))
        else:
            num.append(label.cget("text")[i])
    first_num=""
    second_num=""
    for i in range(len(num)):
        if num[i] not in operations:
            first_num+=str(num[i])
        else:
            index=i
            break
    num2=[]
    num2.extend(num[index+1:])
    for i in range(len(num2)):
        second_num+=str(num2[i])
    if num[index]=="+":
        label.config(text=int(first_num)+int(second_num))
    elif num[index]=="*":
        label.config(text=int(first_num)*int(second_num))
    elif num[index]=="/":
        label.config(text=round(int(first_num)/int(second_num),2))
    elif num[index]=="-":
        label.config(text=int(first_num)-int(second_num))
    else:
        print("Please enter an operation")"""
    

def Delete_function():
    label.config(text="")

    
Plus_Button=Button(window,text="+",bg="pink",fg="black",command=addition_function,font=100,height=3,width=10)
Plus_Button.place(x=980,y=500)
Multiplication_Button=Button(window,text="*",fg="black",bg="pink",command=multiplication_function,font=(20),height=3,width=10)
Multiplication_Button.place(x=980,y=400)
Equal_button=Button(window,text="=",bg="pink",fg="black",command=Equals_function,font=(20),height=3,width=10)
Equal_button.place(x=855,y=500)
Delete_Button=Button(window,text="Delete",bg="pink",fg="black",command=Delete_function,font=(20),height=3,width=10)
Delete_Button.place(x=730,y=500)
Division_Button=Button(window,text="/",bg="pink",fg="black",command=Division_function,font=20,height=3,width=10)
Division_Button.place(x=980,y=300)
Subtraction_Button=Button(window,text="-",bg="pink",fg="black",command=Subtraction_function,font=(20),height=3,width=10)
Subtraction_Button.place(x=980,y=200)

button0=number_button(0,605,200)
button0.button_making()
button1=number_button(1,605,300)
button1.button_making()
button2=number_button(2,605,400)
button2.button_making()
button3=number_button(3,605,500)
button3.button_making()
button4=number_button(4,730,200)
button4.button_making()
button5=number_button(5,730,300)
button5.button_making()
button6=number_button(6,730,400)
button6.button_making()
button7=number_button(7,855,200)
button7.button_making()
button8=number_button(8,855,300)
button8.button_making()
button9=number_button(9,855,400)
button9.button_making()

window.mainloop()