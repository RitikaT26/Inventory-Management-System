from tkinter import *
from tkinter import messagebox
import mysql.connector as sq
from PIL import ImageTk, Image
import subprocess

sepal=Tk()
sepal.geometry("1000x600")
sepal.title("Reset Password Form")

#-----------------bg image----------------
img=Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\loginbg.jpg")
reimg= img.resize((1000,700))
bgimg=ImageTk.PhotoImage(reimg)
bgLabel= Label(sepal, image= bgimg).place(x=0,y=0)

#-----------------heading 1-----------------
head= Label(sepal, text="RESET PASSWORD", font=("times new roman", 26, "bold")).pack(padx=0, pady=65)

#-------------logo------------------------
ima1= Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\logo.png")
reima1= ima1.resize((150,70))
img1=ImageTk.PhotoImage(reima1)
panel1= Label(sepal, image= img1).place(x=420, y=120)

#-------------courtesy footer-------------
label= Label(sepal, text= "Developed By Ritika Talwar", font=("times new roman", 11))
label.place(x=410 ,y=450)

#---------------functions-----------------
def on_enter(event):
    if tb1.get()=="Username":
        tb1.delete(0,END)
    elif tb2.get()=="New Password":
        tb2.delete(0,END)
    elif tb3.get()== "Confirm Password":
        tb3.delete(0,END)

def change_password():
    if tb1.get()=='' or tb2.get()=='' or tb3.get()=='':
        messagebox.showerror('ERROR', "All Fields are required.")
    elif tb2.get() != tb3.get():
        messagebox.showerror('ERROR', "Password Mismatched")
    else:
        con= sq.connect(host="localhost", user="root", passwd="2115", database="project")
        cursor= con.cursor()
        cursor.execute("select * from login where username='{}' and password='{}'".format(tb1.get(), tb2.get()))
        s= cursor.fetchone()
        if s !=None:
            messagebox.showerror('ERROR','Invalid Username or Password')
        else:
            cursor.execute("update login set password='{}' where username='{}'".format(tb2.get(),tb1.get()))
            con.commit()
            messagebox.showinfo('Password Change Successful', 'Password Change Successful')
                
def login():
    subprocess.Popen(["python", "LOGIN FORM.py"])
    sepal.destroy()

#-------------particulars-----------------
tb1= Entry(sepal, width=25, font=("times new roman", 15))
tb1.place(x=375,y=200)
tb1.insert(0,'Username')
tb1.bind('<FocusIn>', on_enter)
Frame(sepal, width=250, height=1, bg="blue").place(x=375,y=200)

tb2= Entry(sepal, width=25,font=("times new roman", 15))
tb2.place(x=375,y=250)
tb2.insert(0, 'New Password')
tb2.bind('<FocusIn>', on_enter)
Frame(sepal, width=250, height=1, bg="blue").place(x=375,y=250)

tb3= Entry(sepal, width=25,font=("times new roman", 15))
tb3.place(x=375,y=300)
tb3.insert(0, 'Confirm Password')
tb3.bind('<FocusIn>', on_enter)
Frame(sepal, width=250, height=1, bg="blue").place(x=375,y=300)

submit_button= Button(sepal, width=25, text="SUBMIT", command=change_password, font=("times new roman", 15, "bold"), bg="white", fg="black").place(x=350,y=350)

login_button= Button(sepal, text="BACK TO LOGIN SCREEN", command=login, font=("times new roman", 11), bg="white", fg="black").place(x=410,y=400)

sepal.mainloop()
