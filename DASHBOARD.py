from tkinter import *
from tkinter import ttk, messagebox, filedialog
import mysql.connector as sq
from PIL import ImageTk, Image
import os
import time
from openpyxl import Workbook

con= sq.connect(host="localhost", user="root", passwd="2115", database="project")
cursor= con.cursor()

stem= Tk()
stem.geometry("1450x650")
stem.title("Inventory Management System|Developed By Ritika Talwar")
stem.configure(background="#cfe2f3")
    
#-------------title---------------------
title= Label(stem, text="Inventory Management System",
             font=("times new roman", 40, "bold"),
             bg="#1792ee", fg="white", anchor=W,
             padx=100).place(x=110,y=0, relwidth=1)

#-------------logo----------------------
ima1= Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\logo.png")
reima1= ima1.resize((150,70))
img1=ImageTk.PhotoImage(reima1)
panel1= Label(stem, image= img1).place(x=0, y=0)

#--------------welcome------------
label1= Label(stem, text="Welcome to Inventory Management System" ,bg="#C5C6D0", font=("times new roman", 15))
label1.place(x=0,y=70, height=20, relwidth=1)

#--------------footer courtesy-----------
label2= Label(stem, text="Inventory Management System| Developed By Ritika Talwar",bg="#C5C6D0", font=("times new roman", 15))
label2.pack(side=BOTTOM, fill=X)

#------------------clock-----------------
label3=Label(stem)
label3.place(x=970,y=20)

label4=Label(stem)
label4.place(x=1120,y=20)

def display_date():
    d=time.strftime("%d.%m.%Y")
    label3.config(text=d, bg='#73baf9', fg='white', font=('Times New Roman', 20, 'bold'))
    label3.after(100,display_date)

def display_time():
    t=time.strftime("%I:%M:%S %p")
    label4.config(text=t, bg='#73baf9', fg='white', font=('Times New Roman', 20, 'bold'))
    label4.after(100,display_time)
    
display_date()
display_time()

#-------------sql table frame------------
sqlframe= Frame(stem, relief=RIDGE)
sqlframe.place(x=220,y=100,width=1000,height=500)

inventtree= ttk.Treeview(sqlframe, columns=("Department Code(Department Name)","Material Code",
                                            "Material Name","Unit of Measurement (UOM)",
                                            "Quantity", "Price of one Product",
                                            "Total Price","Date of Last Inventory Update"))
inventtree.pack(fill=BOTH, expand=True)

inventtree.heading("Department Code(Department Name)", text="Department Code (Dept. Name)")
inventtree.heading("Material Code", text="Material Code")
inventtree.heading("Material Name", text="Material Name")
inventtree.heading("Unit of Measurement (UOM)", text="Unit of Measurement (UOM)")
inventtree.heading("Quantity", text="Quantity")
inventtree.heading("Price of one Product", text="Price of one Product")
inventtree.heading("Total Price", text="Total Price")
inventtree.heading("Date of Last Inventory Update", text="Date of Last Inventory Update")

inventtree.column("Department Code(Department Name)", width=200, anchor='center')
inventtree.column("Material Code", width=100, anchor='center')
inventtree.column("Material Name", width=100, anchor='center')
inventtree.column("Unit of Measurement (UOM)", width=200, anchor='center')
inventtree.column("Quantity", width=100, anchor='center')
inventtree.column("Price of one Product", width=150, anchor='center')
inventtree.column("Total Price", width=100, anchor='center')
inventtree.column("Date of Last Inventory Update", width=200, anchor='center')

inventtree.config(show="headings", padding=(5,5,5,5))

scroll_h= Scrollbar(sqlframe,orient=HORIZONTAL)
scroll_h.pack(side=BOTTOM, fill=X)
scroll_v= Scrollbar(sqlframe,orient=VERTICAL)    
scroll_v.pack(side=RIGHT, fill=Y)

inventtree.configure(xscrollcommand=scroll_h.set, yscrollcommand=scroll_v.set)

scroll_h.config(command=inventtree.xview)
scroll_v.config(command=inventtree.yview)

cursor.execute("select * from inventory")
rows= cursor.fetchall()
for q in rows:
    inventtree.insert("",'end', values=q)
    
#--------add records subpage------------
def insertRecord():
    addRec= Toplevel()
    addRec.geometry("600x450")
    addRec.resizable(False,False)
    addRec.title("Add Records")
    addRec.configure(background="#61b1f7")

    l1= Label(addRec, text="INSERT STOCK RECORD", width=35, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l1.place(x=0,y=10)

    l2= Label(addRec, text="Department Code (Dept. Name):", font= ("times new roman", 14))
    l2.place(x=10,y=60)
    l3= Label(addRec, text="Material Code:", font= ("times new roman", 14))
    l3.place(x=10,y=100)
    l4= Label(addRec, text="Material Name:", font= ("times new roman", 14))
    l4.place(x=10,y=140)
    l5= Label(addRec, text="Unit of Measurement (UOM):", font= ("times new roman", 14))
    l5.place(x=10,y=180)
    l6= Label(addRec, text="Quantity:", font= ("times new roman", 14))
    l6.place(x=10,y=220)
    l7= Label(addRec, text="Price of One Product:", font= ("times new roman", 14))
    l7.place(x=10,y=260)
    l8= Label(addRec, text="Date of Inventory Update:", font= ("times new roman", 14))
    l8.place(x=10,y=300)

    tb1= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb1.place(x=300,y=60)
    tb2= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb2.place(x=300,y=100)
    tb3= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb3.place(x=300,y=140)
    tb4= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb4.place(x=300,y=180)
    tb5= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb5.place(x=300,y=220)
    tb6= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb6.place(x=300,y=260)
    tb7= Entry(addRec, width=25, font= ("times new roman", 14), fg="black")
    tb7.place(x=300,y=300)
    def addRecord():
        if tb1.get()=='' or tb2.get()=='' or tb3.get()=='' or tb4.get()=='' or tb5.get()=='' or tb6.get()=='' or tb7.get()=='':
           messagebox.showerror('ERROR', "All Fields are required.")
        else:
           cursor.execute("insert into inventory(department, material_code,material_name, uom, quantity, price_of_one_material, date_of_update) values('{}','{}','{}','{}','{}','{}','{}')".format(tb1.get(), tb2.get(), tb3.get(), tb4.get(), tb5.get(), tb6.get(), tb7.get()))
           con.commit()
           cursor.execute("select * from inventory")
           fetch=cursor.fetchall()
           inventtree.delete(*inventtree.get_children())
           for i in fetch:
               data_list= list(i)
               inventtree.insert('', END, values=i)

           r= messagebox.askyesno('Insert Record', "Record Inserted. Would you like to insert more stock records?")
           if r:
               tb1.delete(0,END)
               tb2.delete(0,END)
               tb3.delete(0,END)
               tb4.delete(0,END)
               tb5.delete(0,END)
               tb6.delete(0,END)
               tb7.delete(0,END)
           else:
               addRec.destroy()
    b1= Button(addRec, text="INSERT RECORD", width=20, command=addRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b1.place(x=175, y=350)

#---------delete record subpage---------
def deleteRecord():
    delRec= Toplevel()
    delRec.geometry("550x250")
    delRec.resizable(False,False)
    delRec.title("Delete Records")
    delRec.configure(background="#61b1f7")

    l11= Label(delRec, text="DELETE STOCK RECORD", width=32, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l11.place(x=0,y=10)

    l9= Label(delRec, text="Material Code:", font= ("times new roman", 14))
    l9.place(x=50,y=100)
    l10= Label(delRec, text="Material Name:", font= ("times new roman", 14))
    l10.place(x=50,y=140)

    tb8= Entry(delRec, width=25, font= ("times new roman", 14), fg="black")
    tb8.place(x=300,y=100)
    tb9= Entry(delRec, width=25, font= ("times new roman", 14), fg="black")
    tb9.place(x=300,y=140)
    def delRecord():
        if tb8.get()=='' and tb9.get()=='':
           messagebox.showerror('ERROR', "Atleast One of the Fields is required.")
        else:
           cursor.execute("delete from inventory where material_code= '{}' or material_name='{}'".format(tb8.get(),tb9.get()))
           con.commit()
           cursor.execute("select * from inventory")
           fetch=cursor.fetchall()
           inventtree.delete(*inventtree.get_children())
           for i in fetch:
               data_list= list(i)
               inventtree.insert('', END, values=i)
           r= messagebox.askyesno('Delete Record', "Record Deleted. Would you like to delete more stock records?")
           if r:
               tb8.delete(0,END)
               tb9.delete(0,END)
           else:
               delRec.destroy()

    b2= Button(delRec, text="DELETE RECORD", width=20, command=delRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b2.place(x=150, y=200)

#---------update record subpage---------
def updateRecord():
    uptRec= Toplevel()
    uptRec.geometry("600x400")
    uptRec.resizable(False,False)
    uptRec.title("Update Records")
    uptRec.configure(background="#61b1f7")

    l12= Label(uptRec, text="UPDATE STOCK RECORD", width=37, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l12.place(x=0,y=10)

    l13= Label(uptRec, text="Select Material Code/ Name: ", font= ("times new roman", 14))
    l13.place(x=10,y=60)
    opt=['Select Column','material_code', 'material_name']
    drop_one=StringVar(uptRec)
    drop_one.set(opt[0])
    drop= OptionMenu(uptRec, drop_one, *opt)
    drop.place(x=270, y=60)
    
    l14= Label(uptRec, text="Enter Material Details:", font= ("times new roman", 14))
    l14.place(x=10,y=100)
    l15= Label(uptRec, text="Column to Update Choice: ", font= ("times new roman", 14), fg="black")
    l15.place(x=10, y=140)

    
    options=['Select Column','department', 'material_code', 'material_name', 'uom', 'quantity', 'price_of_one_material', 'total_price']
    dropdown_one=StringVar(uptRec)
    dropdown_one.set(options[0])
    dropdown= OptionMenu(uptRec, dropdown_one, *options)
    dropdown.place(x=270, y=140)

    l16= Label(uptRec, text="Updated Entry:", font= ("times new roman", 14))
    l16.place(x=10, y=200)
    l16= Label(uptRec, text="Date of Inventory Update:", font= ("times new roman", 14))
    l16.place(x=10, y=250)

    tb10= Entry(uptRec, width=25, font= ("times new roman", 14), fg="black")
    tb10.place(x=270,y=100)
    tb11= Entry(uptRec, width=25, font= ("times new roman", 14), fg="black")
    tb11.place(x=270,y=200)
    tb12= Entry(uptRec, width=25, font= ("times new roman", 14), fg="black")
    tb12.place(x=270,y=250)
    
    def uptRecord():
        if tb10.get()=='' and tb11.get()=='' and tb12.get()=='':
           messagebox.showerror('ERROR', "The fields are required.")
        elif dropdown_one=='Select Column' or drop_one=='Select Column':
           messagebox.showerror('ERROR', "Column Dropdown Details not selected.")
        else:
           if tb11.get().strip() == "" or tb10.get().strip() == "":
               new_value = None

           query = "update inventory set `{}`= %s where `{}`= %s ".format(dropdown_one.get(), drop_one.get())
           values= (tb11.get(), tb10.get())
           cursor.execute(query, values)
           con.commit()

           query2= "update inventory set date_of_update= %s where `{}`= %s ".format(drop_one.get())
           val= (tb12.get(), tb10.get())
           cursor.execute(query2, val)
           con.commit()
           
           cursor.execute("select * from inventory")
           fetch=cursor.fetchall()
           inventtree.delete(*inventtree.get_children())
           for i in fetch:
               data_list= list(i)
               inventtree.insert('', END, values=i)
           r= messagebox.askyesno('Update Record', "Record Updated. Would you like to update more stock records?")
           if r:
               tb10.delete(0,END)
               tb11.delete(0,END)
               drop_one.set(options[0])
           else:
               uptRec.destroy()

    b3= Button(uptRec, text="UPDATE RECORD", width=20, command=uptRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b3.place(x=150, y=350)

#---------search record subpage---------
def searchRecord():
    seaRec= Toplevel()
    seaRec.geometry("600x450")
    seaRec.resizable(False,False)
    seaRec.title("Search Records")
    seaRec.configure(background="#61b1f7")

    l17= Label(seaRec, text="SEARCH STOCK RECORD", width=37, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l17.place(x=0,y=10)

    l18= Label(seaRec, text="Department Code (Dept.Name):", font= ("times new roman", 14))
    l18.place(x=10,y=60)
    l19= Label(seaRec, text="Material Code:", font= ("times new roman", 14))
    l19.place(x=10,y=100)
    l20= Label(seaRec, text="Material Name:", font= ("times new roman", 14))
    l20.place(x=10,y=140)
    l21= Label(seaRec, text="Unit of Measurement (UOM):", font= ("times new roman", 14))
    l21.place(x=10,y=180)
    l22= Label(seaRec, text="Quantity:", font= ("times new roman", 14))
    l22.place(x=10,y=220)
    l23= Label(seaRec, text="Price of One Product:", font= ("times new roman", 14))
    l23.place(x=10,y=260)
    l24= Label(seaRec, text="Total Price:", font= ("times new roman", 14))
    l24.place(x=10,y=300)
    l25= Label(seaRec, text="Date of Inventory Update:", font= ("times new roman", 14))
    l25.place(x=10,y=340)

    tb13= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb13.place(x=300,y=60)
    tb14= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb14.place(x=300,y=100)
    tb15= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb15.place(x=300,y=140)
    tb16= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb16.place(x=300,y=180)
    tb17= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb17.place(x=300,y=220)
    tb18= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb18.place(x=300,y=260)
    tb19= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb19.place(x=300,y=300)
    tb20= Entry(seaRec, width=25, font= ("times new roman", 14), fg="black")
    tb20.place(x=300,y=340)
    def seaRecord():
        if tb13.get()=='' and tb14.get()=='' and tb15.get()=='' and tb16.get()=='' and tb17.get()=='' and tb18.get()=='' and tb19.get()=='' and tb20.get()=='':
           messagebox.showerror('ERROR', "Atleast One of the Fields is required.")
        else:
           department_value = tb13.get()
           material_code_value = tb14.get()
           material_name_value = tb15.get()
           uom_value = tb16.get()
           quantity_value = tb17.get()
           price_of_one_material_value = tb18.get()
           total_price_value = tb19.get()
           date_of_update_value = tb20.get() 
           query = "SELECT * FROM inventory WHERE department=%s OR material_code=%s OR material_name=%s OR uom=%s OR quantity=%s OR price_of_one_material=%s OR total_price=%s OR date_of_update=%s"

           if not date_of_update_value.strip():
              date_of_update_value = None
           values = (department_value,material_code_value,material_name_value,uom_value,quantity_value,price_of_one_material_value,total_price_value,date_of_update_value)
           cursor.execute(query, values)
           fetched_data= cursor.fetchall()
           inventtree.delete(*inventtree.get_children())
           for h in fetched_data:
               data_list= list(h)
               inventtree.insert('',"end", values=h)
           rash= messagebox.showinfo("Search Record","Please check the searches in the table.")
           seaRec.destroy()
    b4= Button(seaRec, text="SEARCH RECORD", width=20, command=seaRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b4.place(x=150, y=400)
    

#-------grouping data subpage--------
def groupRecord():
    segRec= Toplevel()
    segRec.geometry("550x300")
    segRec.title("Group Record")
    segRec.resizable(False,False)
    segRec.configure(background="#61b1f7")
    l26= Label(segRec, text="GROUP STOCK RECORD", width=32, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l26.place(x=0,y=10)
    
    l27= Label(segRec, text="Group according to:", font= ("times new roman", 14))
    l27.place(x=10,y=60)
    option=['Select Column','department', 'material_code', 'material_name', 'uom', 'quantity', 'price_of_one_material', 'total_price', 'date_of_update']
    down_one=StringVar(segRec)
    down_one.set(option[0])
    down= OptionMenu(segRec, down_one, *option)
    down.place(x=250, y=60)
    def groRecord():
        selected_column = down_one.get()
        if selected_column == 'Select Column':
            messagebox.showerror('ERROR', "Column Dropdown Details not selected.")
        else:
            def groPage():
                groRec = Toplevel()
                groRec.geometry("570x300")
                groRec.title("Grouped Record")
                groRec.resizable(False, False)
                groRec.configure(background="#33a4f9")
                l27 = Label(groRec, text="GROUPED STOCK RECORD", width=32, font=("tahoma", 20, "bold"), fg="white", bg="#33a4f9")
                l27.place(x=0, y=10)

                sqlframe2 = Frame(groRec, relief=RIDGE)
                sqlframe2.place(x=50, y=70, width=500, height=200)

                inventherb = ttk.Treeview(sqlframe2, columns=("Column", "No. of Occurrences"))
                inventherb.pack(fill=BOTH, expand=1)
                inventherb.heading("Column", text=selected_column)
                inventherb.heading("No. of Occurrences", text="No. of Occurrences")
                inventherb.column("Column", width=200, anchor='center')
                inventherb.column("No. of Occurrences", width=100, anchor='center')

                inventherb.config(show="headings", padding=(5,5,5,5))
                inventherb.delete(*inventherb.get_children())

                cursor.execute("SELECT `{}`, COUNT(`{}`) FROM inventory GROUP BY `{}`".format(selected_column, selected_column, selected_column))
                data_list = cursor.fetchall()
                for data in data_list:
                    col_val, occur= data
                    inventherb.insert('', 'end', values= (col_val, occur))
                rush = messagebox.showinfo("Group Record", "The table is grouped successfully.")
        groPage()
        segRec.destroy()
        
    b5= Button(segRec, text="GROUP STOCK RECORD", width=25, command=groRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b5.place(x=100, y=150)


#---------sort record subpage---------
def sortRecord():
    
    sortRec= Toplevel()
    sortRec.geometry("550x250")
    sortRec.title("Sort Records")
    sortRec.configure(background="#61b1f7")

    l28= Label(sortRec, text="SORT STOCK RECORD", width=30, font= ("tahoma", 20, "bold"),fg="white", bg="#61b1f7")
    l28.place(x=0,y=10)

    l29= Label(sortRec, text="Column Choice: ", font= ("times new roman", 14), fg="black")
    l29.place(x=20, y=60)
    l30= Label(sortRec, text="Order: ", font= ("times new roman", 14), fg="black")
    l30.place(x=20, y=100)

    options1=['Select Column','department', 'material_code', 'material_name', 'uom', 'quantity', 'price_of_one_material', 'total_price', 'date_of_update']
    dropdown_one1=StringVar(sortRec)
    dropdown_one1.set(options1[0])
    dropdown1= OptionMenu(sortRec, dropdown_one1, *options1)
    dropdown1.place(x=250, y=60)
    
    radio_one= StringVar()
    radio_one.set("Ascending")
    radio_button1= Radiobutton(sortRec, text="Ascending", value="Ascending", variable=radio_one) 
    radio_button1.place(x=250 ,y=100)
    radio_button2= Radiobutton(sortRec, text="Descending", value="Descending", variable=radio_one) 
    radio_button2.place(x=350 ,y=100)

    l31= Label(sortRec, font= ("times new roman", 14), fg="black")
    l31.place(x=100,y=140)
    def radio_select():
        select_option= radio_one.get()
        l31.config(text= select_option)
    radio_button1.config(command=radio_select)
    radio_button2.config(command=radio_select)
    
    def sortingRecord():
        if dropdown_one1.get()=='Select Column':
           messagebox.showerror('ERROR', "Column to Update not selected.")
        else:
            order_by = "ASC" if radio_one.get() == "Ascending" else "DESC"
            query = "SELECT * FROM inventory ORDER BY `{}` {}".format(dropdown_one1.get(), order_by)
            cursor.execute(query)
            data=cursor.fetchall()
            inventtree.delete(*inventtree.get_children())
            for p in data:
               data_list= list(p)
               inventtree.insert('',"end", values=p)
        messagebox.showinfo('Sort Records', "Records are sorted accordingly")
        sortRec.destroy()
        
    b6= Button(sortRec, text="SORT RECORD", width=20, command=sortingRecord, font= ("times new roman", 16, "underline"), fg="black", bg="#61b1f7")
    b6.place(x=150, y=200)

#-------------exit message-------------
def exit():
    abc= messagebox.askyesno('Want to Exit?',"Are you sure you want to exit?")
    if abc:
        messagebox.showinfo('Thank You!','Thank You!')
        stem.destroy()

#--------------top menu-----------------
frame1= Frame(stem, bd=2, relief=RIDGE)
frame1.place(x=5,y=120,width=200,height=475)
label2= Label(frame1, text="MENU", font=("times new roman", 24, "bold"),bg="#083f72", fg="white").pack(side=TOP, fill=X)

ima2= Image.open("D:\SCHOOL PROJECTS\CLASS 12 PROJECTS\COMPUTER SCIENCE CLASS 12 PROJECT\PHOTOS\download.jpeg")
reima2= ima2.resize((200,115))
img2=ImageTk.PhotoImage(reima2)
panel2= Label(frame1, image= img2).pack(side=TOP, fill=X)    
    
button2= Button(frame1, text="ADD STOCK", command=insertRecord, font=("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button3= Button(frame1, text="DELETE STOCK", command=deleteRecord, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button4= Button(frame1, text="UPDATE STOCK", command=updateRecord, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button5= Button(frame1, text="SEARCH STOCK", command=searchRecord, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button6= Button(frame1, text="GROUP STOCK", command=groupRecord, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button7= Button(frame1, text="SORT STOCK", command=sortRecord, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
button8= Button(frame1, text="LOGOUT", command=exit, font= ("times new roman", 16, "bold"), bg="#0b14eb", fg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)

    
stem.mainloop()
