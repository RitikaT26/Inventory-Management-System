from tkinter import *
from tkinter import messagebox
import mysql.connector as sq
from PIL import ImageTk, Image
import subprocess

root=Tk()
root.geometry("1000x600")
root.title("Registration Form")
#--------------functions------------------
def connect_db():
    if tb1.get()=='' or tb2.get()=='' or tb3.get()=='' or tb4.get()=='':
        messagebox.showerror('ERROR', "All Fields are required.")
    elif tb3.get() != tb4.get():
        messagebox.showerror('ERROR', "Password Mismatched")
    else:
        con= sq.connect(host="localhost", user="root", passwd="2115", database="project")
        cursor= con.cursor()

        cursor.execute("select * from login where username= '{}'".format(tb1.get()))
        s= cursor.fetchone()
        if s !=None:
            messagebox.showerror('ERROR','Username Exists Already')
        else:               
            cursor.execute("insert into login values('{}', '{}', '{}')".format(tb1.get(),tb2.get(),tb3.get()))
            con.commit()
            messagebox.showinfo('Registration Successful', 'Registration Successful')

def login():
    subprocess.Popen(["python", "LOGIN FORM.py"])
    root.destroy()

#-----------------bg image----------------
img=Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\loginbg.jpg")
reimg= img.resize((1000,700))
bgimg=ImageTk.PhotoImage(reimg)
bgLabel= Label(root, image= bgimg).place(x=0,y=0)

#-----------------heading 1-----------------
head= Label(root, text="CREATE A NEW ACCOUNT", font=("times new roman", 26, "bold")).pack(padx=0, pady=65)

#-------------logo------------------------
ima1= Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\logo.png")
reima1= ima1.resize((150,70))
img1=ImageTk.PhotoImage(reima1)
panel1= Label(root, image= img1).place(x=420, y=120)

#-------------courtesy footer-------------
label= Label(root, text= "Developed By Ritika Talwar", font=("times new roman", 11))
label.place(x=400 ,y=440)

#-----------------particulars-------------------
empl_label= Label(root, text="Employee Code:", font=("times new roman", 16)).place(x=200, y=200)
user_label= Label(root, text="Username:", font=("times new roman", 16)).place(x=200, y=250)
pass_label= Label(root, text="Password:", font=("times new roman", 16)).place(x=200,y=300)
confirm_label= Label(root, text="Confirm Password:", font=("times new roman", 16)).place(x=200,y=350)

tb1= Entry(root, width=25, font= ("times new roman", 14), fg="black")
tb1.place(x=550,y=200)
tb2= Entry(root, width=25, font= ("times new roman", 14), fg="black")
tb2.place(x=550,y=250)
tb3= Entry(root, width=25, font= ("times new roman", 14), fg="black")
tb3.place(x=550,y=300)
tb4= Entry(root, width=25, font= ("times new roman", 14), fg="black")
tb4.place(x=550,y=350)


register_button= Button(root, width=15,command=connect_db, text="SUBMIT", font=("times new roman", 16, "bold"), bg="white", fg="black").place(x=250,y=390)

login_button= Button(root, text="BACK TO LOGIN SCREEN", command= login, font=("times new roman", 11), fg="black").place(x=550,y=400)





root.mainloop()

