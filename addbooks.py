from tkinter import *
from tkinter import ttk,messagebox
from PIL import ImageTk,Image
import mysql.connector as m
import main
con=m.connect(host='localhost', user='root',password='9582721882',database='tkinter_practice')
cursorob=con.cursor()

class addbook(Toplevel):
    def __init__(self):
        Toplevel.__init__(self)

        self.geometry('650x650+500+100')
        self.title('Add Books')
        self.resizable(False,False)

        #########  FRAMES ##########
        topframe=Frame(self,height=150,bg='white')
        topframe.pack(fill=X)
        bottomframe=Frame(self,height=500,bg='lavender')
        bottomframe.pack(fill=X)

        ########## HEADING AND TOP IMAGE ##########
        icon=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\add books.jpg")
        resize=icon.resize((90,90))
        self.img=ImageTk.PhotoImage(resize)
        self.h_img=Label(topframe,image=self.img,bg='white')
        self.h_img.place(x=190,y=30)
        self.heading=Label(topframe,text='Add Book',fg='orange',bg='white',
                           font='arial 18 bold')
        self.heading.place(x=290,y=55)

        ########## LABEL AND ENTRY WIDGETS ###########
        name=Label(bottomframe,text='Name of the Book:',font='arial 15 bold',fg='black',bg='lavender')
        name.place(x=80,y=20)
        self.name_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.name_entry.place(x=310,y=20)

        author=Label(bottomframe,text='Name of the Author:',font='arial 15 bold',fg='black',bg='lavender')
        author.place(x=80,y=70)
        self.author_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.author_entry.place(x=310,y=70)

        page=Label(bottomframe,text='No. of pages in Book:',font='arial 15 bold',fg='black',bg='lavender')
        page.place(x=80,y=120)
        self.page_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.page_entry.place(x=310,y=120)

        language=Label(bottomframe,text='Language of the Book:',font='arial 15 bold',fg='black',bg='lavender')
        language.place(x=80,y=170)
        self.language_entry=Entry(bottomframe,width=30,bd=3,font='times 14')
        self.language_entry.place(x=310,y=170)

        submit=Button(bottomframe,text='Add Book',bd=3,font='Arial 13 bold',relief=GROOVE,
                      command=self.transfer)
        submit.place(x=350,y=230)

    def transfer(self):
        naam=self.name_entry.get()
        author=self.author_entry.get()
        page=self.page_entry.get()
        lang=self.language_entry.get()

        if (naam and author and page and lang !=''):
            try:
                status=0
                cursorob.execute('select * from books')
                n=cursorob.fetchall()
                m=len(n)
                ID=m+1
                cursorob.execute('insert into books values({},"{}","{}",{},"{}",{})'.
                                    format(ID,naam,author,page,lang,status))
                con.commit()
                
                messagebox.showinfo('Succesfull','Data Uploaded Successfully')
                self.destroy()
            except:
                messagebox.showerror('Warning','Data could not be uploaded try again')
                pass
        else:
            messagebox.showerror('Error','Fields cannot be empty')
            pass





