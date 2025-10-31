from tkinter import *
from tkinter import ttk, messagebox
from PIL import ImageTk,Image
import mysql.connector as m
con=m.connect(host='localhost', user='root',password='9582721882',database='tkinter_practice')
cursorob=con.cursor()

class Issue(Toplevel):
    def __init__(self):
        Toplevel.__init__(self)

        self.title('Issue Book')
        self.geometry('650x650+500+100')
        self.resizable(False,False)

        #### FRAMES ####
        topframe=Frame(self,height=150,bg='white')
        topframe.pack(fill=X)
        bottomframe=Frame(self,height=500,bg='honeydew2')
        bottomframe.pack(fill=X)

        ########## HEADING AND TOP IMAGE ##########
        icon=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\give book.webp")
        resize=icon.resize((90,90))
        self.img=ImageTk.PhotoImage(resize)
        self.h_img=Label(topframe,image=self.img,bg='white')
        self.h_img.place(x=190,y=30)
        self.heading=Label(topframe,text='Issue Book',fg='orange',bg='white',
                           font='arial 18 bold')
        self.heading.place(x=290,y=55)

        ########## COMBOBOX ###########
        cursorob.execute('select * from books where status=0')
        books=cursorob.fetchall()
        book_list=[]
        for i in books:
            book_list.append(str(i[0])+'.'+i[1])
        
        self.book_name=StringVar()
        bname=Label(bottomframe,text='Book Name:',font='arial 15 bold',fg='black',bg='lavender')
        bname.place(x=80,y=20)
        self.combo_bname=ttk.Combobox(bottomframe,textvariable=self.book_name,state='readonly')
        self.combo_bname['values']=book_list
        self.combo_bname.place(x=260,y=20)
        
        cursorob.execute('select * from member')
        members=cursorob.fetchall()
        mem_list=[]
        for i in members:
            mem_list.append(str(i[0])+'.'+i[1])
        self.mem_name=StringVar()
        mname=Label(bottomframe,text='Member Name:',font='arial 15 bold',fg='black',bg='lavender')
        mname.place(x=80,y=70)
        self.combo_name=ttk.Combobox(bottomframe,textvariable=self.mem_name,state='readonly')
        self.combo_name['values']=mem_list
        self.combo_name.place(x=260,y=70)

        

        submit=Button(bottomframe,text='Issue Book',bd=3,font='Arial 13 bold',relief=GROOVE,
                      command=self.lend_book)
        submit.place(x=250,y=110)

    def lend_book(self):
        bokname=self.book_name.get()
        bname=bokname.split('.')
        bookid=int(bname[0])
        book_name=bname[1]

        mem_input=self.mem_name.get()
        mem=mem_input.split('.')
        mem_id=int(mem[0])
        mname=self.mem_name.get()
        if (bokname and mname!=''):
            try:
                cursorob.execute('insert into book_issued values({},{},"{}")'.
                                    format(mem_id,bookid,book_name))
                con.commit()
                messagebox.showinfo('Issued','Book Issued')
                cursorob.execute('update books set status=1 where book_id={}'.format(bookid))
                con.commit()
                self.destroy()
            except:
                messagebox.showerror('Error','Book Could not be Issued try again')
                pass
        else:
            messagebox.showerror('Warning','Fields Cannot be Empty')
            pass
