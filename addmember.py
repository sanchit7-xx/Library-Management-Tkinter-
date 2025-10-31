from tkinter import *
from tkinter import messagebox
from PIL import ImageTk,Image
import mysql.connector as m
con=m.connect(host='localhost', user='root',password='9582721882',database='tkinter_practice')
cursorob=con.cursor()

class mem(Toplevel):
    def __init__(self):
        Toplevel.__init__(self)
        self.title('Add Member')
        self.geometry('650x650+500+100')

        #### FRAMES ####
        topframe=Frame(self,height=150,bg='white')
        topframe.pack(fill=X)
        bottomframe=Frame(self,height=500,bg='khaki')
        bottomframe.pack(fill=X)

        ########## HEADING AND TOP IMAGE ##########
        icon=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\add member.webp")
        resize=icon.resize((90,90))
        self.img=ImageTk.PhotoImage(resize)
        self.h_img=Label(topframe,image=self.img,bg='white')
        self.h_img.place(x=190,y=30)
        self.heading=Label(topframe,text='Add Member',fg='orange',bg='white',
                           font='arial 18 bold')
        self.heading.place(x=290,y=55)

        ########## LABEL AND ENTRY WIDGETS ###########
        fname=Label(bottomframe,text='First Name:',font='arial 15 bold',fg='black',bg='khaki')
        fname.place(x=80,y=40)
        self.fname_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.fname_entry.place(x=210,y=40)

        lname=Label(bottomframe,text='Last Name:',font='arial 15 bold',fg='black',bg='khaki')
        lname.place(x=80,y=90)
        self.lname_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.lname_entry.place(x=210,y=90)

        phone=Label(bottomframe,text='Phone No.:',font='arial 15 bold',fg='black',bg='khaki')
        phone.place(x=80,y=140)
        self.phone_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.phone_entry.place(x=210,y=140)

        submit=Button(bottomframe,text='Add Member',bd=3,font='Arial 13 bold',relief=GROOVE,
                      command=self.addmem)
        submit.place(x=250,y=200)

    def addmem(self):
        naam=self.fname_entry.get()+' '+self.lname_entry.get()
        ph=int(self.phone_entry.get())

        if(naam and ph !=''):
            try:
                cursorob.execute('select * from member')
                m=cursorob.fetchall()
                mid=len(m)+1
                cursorob.execute('insert into member values({},"{}",{})'.format(mid,naam,ph))
                con.commit()
                messagebox.showinfo('Successfull','Data Uploaded Successfully')
                self.destroy()
            except:
                messagebox.showerror('Error','Data could not be uploaded try again')
                pass
        else:
            messagebox.showerror('Warning','Fields Cannot be empty')
            pass


