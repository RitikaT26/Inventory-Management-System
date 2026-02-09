from tkinter import *
from tkinter import messagebox
import mysql.connector as sq
from PIL import ImageTk, Image
import subprocess

leaf=Tk()
leaf.geometry("1000x600")
leaf.title("Login Form")

#-----------------bg image----------------
img=Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\loginbg.jpg")
reimg= img.resize((1000,700))
bgimg=ImageTk.PhotoImage(reimg)
bgLabel= Label(leaf, image= bgimg).place(x=0,y=0)

#-----------------heading-----------------
head= Label(leaf, text="INVENTORY MANAGEMENT SYSTEM", font=("times new roman", 26, "bold")).pack(padx=0, pady=70)

#-------------logo------------------------
ima1= Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\logo.png")
reima1= ima1.resize((150,70))
img1=ImageTk.PhotoImage(reima1)
panel1= Label(leaf, image= img1).place(x=420, y=130)

#-------------courtesy footer-------------
label= Label(leaf, text= "Developed By Ritika Talwar", font=("times new roman", 11))
label.place(x=400 ,y=440)

#-----------------functions---------------
def on_enter(event):
    if tb1.get()=="Username":
        tb1.delete(0,END)
    elif tb2.get()=="Password":
        tb2.delete(0,END)

def login():
    if tb1.get()=='' or tb2.get()=='':
        messagebox.showerror('ERROR', "All Fields are required.")
    else:
        con= sq.connect(host="localhost", user="root", passwd="2115", database="project")
        cursor= con.cursor()
        cursor.execute("select * from login where username='{}' and password='{}'".format(tb1.get(), tb2.get()))
        s= cursor.fetchone()
        if s:
            messagebox.showinfo('Login Successful', 'Login Successful')
            xyz= subprocess.Popen(["python", "DASHBOARD.py"])
            if xyz:
               leaf.destroy()
        else:
            messagebox.showerror('Invalid Username or Password', 'Invalid Username or Password')
            tb1.delete(0,END)
            tb2.delete(0,END)
        
           
def signup():
    subprocess.Popen(["python", "REGISTRATION FORM.py"])
    leaf.destroy()

def forgot_password():
    subprocess.Popen(["python", "RESET PASSWORD FORM.py"])
    leaf.destroy()    

#-----------------particulars-------------
tb1= Entry(leaf, width=25, font=("times new roman", 15))
tb1.place(x=375,y=220)
tb1.insert(0,'Username')
tb1.bind('<FocusIn>', on_enter)
Frame(leaf, width=250, height=1, bg="blue").place(x=375,y=220)

tb2= Entry(leaf, width=25,font=("times new roman", 15))
tb2.place(x=375,y=270)
tb2.insert(0, 'Password')
tb2.bind('<FocusIn>', on_enter)
Frame(leaf, width=250, height=1, bg="blue").place(x=375,y=270)


login_button= Button(leaf, width=20, text="LOGIN", command=login, font=("times new roman", 16, "bold"), bg="white", fg="black").place(x=380,y=320)
forget_button= Button(leaf, text="Forgot Password?", command=forgot_password, font=("times new roman", 11), bg="White", fg="black").place(x=380,y=370)
new_account_button= Button(leaf, text="Create an account", command=signup, font=("times new roman", 11), fg="black").place(x=510,y=370)





leaf.mainloop()
