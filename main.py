from tkinter import *
from tkinter import ttk,messagebox
from PIL import ImageTk,Image
import mysql.connector as m
con=m.connect(host='localhost', user='root',password='9582721882',database='tkinter_practice')
cursorob=con.cursor()
import addbooks,addmember,givebook

class Main(object):
    def __init__(self,master):
        self.master=master

        #FRAMES
        mainframe=Frame(master,bg='light grey')
        mainframe.pack()

        topframe=Frame(mainframe,width=1350,height=70,bg='white',relief=SUNKEN,bd=2)
        topframe.pack(side=TOP,fill=X)

        centerframe=Frame(mainframe,width=1350,height=680,bg='#e0f0f0')
        centerframe.pack(side=TOP,fill=X)

        lcenter=Frame(centerframe,width=350,height=680,relief=SUNKEN,borderwidth=2,bg='#e0f0f0')
        lcenter.pack(side=LEFT,fill=X)

        rcenter=Frame(centerframe,width=1000,height=680,relief=RIDGE,borderwidth=2,bg='#e0f0f0')
        rcenter.pack(side=RIGHT,fill=X)

        #SEARCH BAR
        search=LabelFrame(lcenter,text='Search Books',width=350,height=130,bg='#FFF8DC')
        search.place(x=0,y=350)
        self.lbl=Label(search,text='Search:',font='arial 12 bold',bg='#FFF8DC')
        self.lbl.place(x=5,y=20)
        self.entry=Entry(search,width=30,bd=3,relief=RIDGE,font='times 12')
        self.entry.place(x=80,y=20)
        ic=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\search.jpg")
        sbt=ic.resize((30,30))
        self.searchimg=ImageTk.PhotoImage(sbt)
        self.searching=Button(search,text='Search',bg='khaki',bd=4,font='arial 10 bold',
                         relief=GROOVE,command=self.search_book)
        self.searching.place(x=160,y=60)


        #LIBRARY IMAGE
        ic=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\lib manage.jpg")
        lib_manage=ic.resize((340,200))
        self.lib=ImageTk.PhotoImage(lib_manage)
        self.img_lbl=Label(lcenter,image=self.lib)
        self.img_lbl.place(x=2,y=90)
        self.heading=Label(lcenter,text='Library Management System',font='Helvetica 15 bold',bg='#e0f0f0')
        self.heading.place(x=30,y=30)

        #TOPFRAME BUTTONS
        icon=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\add books.jpg")
        resize=icon.resize((60,60))
        self.img=ImageTk.PhotoImage(resize)
        addbook=Button(topframe,text='Add Book',font='arial 10 bold',image=self.img,bg='white',compound=LEFT,
                       relief=RIDGE,command=self.open_addpeople)
        addbook.grid(row=0,column=0,padx=(5,0))
        
        bt2=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\add member.webp")
        bt2_resize=bt2.resize((50,60))
        self.bt2=ImageTk.PhotoImage(bt2_resize)
        addmember=Button(topframe,text='Add Member',font='arial 10 bold',image=self.bt2,
                         compound=LEFT,relief=RIDGE,bg='white',command=self.openam)
        addmember.grid(row=0,column=1,padx=5)

        bt3=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\give book.webp")
        bt3_resize=bt3.resize((50,60))
        self.bt3=ImageTk.PhotoImage(bt3_resize)
        give=Button(topframe,text='  Issue Book',font='arial 12 bold',image=self.bt3,
                    compound=LEFT,relief=RIDGE,bg='white',command=self.book_issue)
        give.grid(row=0,column=2)

        ##### TABS #####
        self.tabs=ttk.Notebook(rcenter,width=1000,height=750)
        self.tabs.pack()
        tab1=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\library.jpg")
        tab1_resize=tab1.resize((30,40))
        self.tab1_image=ImageTk.PhotoImage(tab1_resize)

        tab2=Image.open(r"C:\Users\sanch\Desktop\TKINTER\Library Management\stats.jpg")
        tab2_resize=tab2.resize((30,40))
        self.tab2_image=ImageTk.PhotoImage(tab2_resize)

        self.tab1=ttk.Frame(self.tabs)
        self.tab2=ttk.Frame(self.tabs)
        self.tabs.add(self.tab1,text='Library Management',image=self.tab1_image,compound=LEFT)
        self.tabs.add(self.tab2,text='  Statistics',image=self.tab2_image,compound=LEFT)

        ########## TAB 1 ##########
        #SORT
        sort=LabelFrame(self.tab1,text='List Books',width=320,height=110,bg='#fff8dc')
        sort.place(x=10,y=0)
        self.lbl_sort=Label(sort,text='Sort By',font='arial 12 bold',bg='#fff8dc')
        self.lbl_sort.place(x=110,y=0)
        self.listchoice=IntVar()
        self.rd1=Radiobutton(sort,text='Issued Books',var=self.listchoice,value=1,bg='#fff8dc',font='times 12')
        self.rd2=Radiobutton(sort,text='In Library',var=self.listchoice,value=2,bg='#fff8dc',font='times 12')
        self.rd3=Radiobutton(sort,text='All Books',var=self.listchoice,value=3,bg='#fff8dc',font='times 12')
        self.rd1.place(x=5,y=20)
        self.rd2.place(x=120,y=20)
        self.rd3.place(x=210,y=20)
        self.filter=Button(sort,text='Apply Filter',font='arial 10 bold',bd=4,relief=GROOVE,
                           bg='lightcyan',command=self.sort_books)
        self.filter.place(x=210,y=50)

        #LISTBOX
        self.book_list=Listbox(self.tab1,width=40,height=30,font='times 12 bold',bd=3)
        self.book_list.place(x=0,y=110)
        sc=Scrollbar(self.tab1,orient=VERTICAL,command=self.book_list.yview)
        sc.place(x=325,y=110,height=510)
        self.book_list.config(yscrollcommand=sc.set)
        cursorob.execute('select * from books')
        m=cursorob.fetchall()
        for i in range(len(m)):
            self.book_list.insert(i,str(m[i][0])+'.'+ m[i][1])

        def bookinfo(evt):
            for i in self.book_list.curselection():
                num=self.book_list.get(i)
                ID=num[0]
                cursorob.execute('select * from books where book_id={}'.format(ID))
                m=cursorob.fetchall()
                self.book_details.delete(1.0,END)
                self.book_details.insert(END,'Book Name: '+ m[0][1]+ '\n')
                self.book_details.insert(END,'Author: '+ m[0][2]+ '\n')
                self.book_details.insert(END,'No. of Pages: '+ str(m[0][3])+ '\n')
                self.book_details.insert(END,'Language: '+ m[0][4]+ '\n')

                if m[0][5]!=0:
                    self.book_details.insert(END,'Status: Taken')
                else:
                    self.book_details.insert(END,'Status: Available')
        
        def double(evt):
            global bid
            value=self.book_list.get(self.book_list.curselection())
            bid=value[0]
            cursorob.execute('select status from books where book_id={}'.format(bid))
            m=cursorob.fetchall()
            if m[0][0]==0:
                give_book=Issue()
            else:
                messagebox.showinfo('Taken','Sorry This Book is already Issued')


        self.book_details=Text(self.tab1,width=80,height=30,bd=3,font='times 15 bold')
        self.book_details.place(x=340,y=110)

        self.book_list.bind('<<ListboxSelect>>',bookinfo)
        self.book_list.bind('<Double-Button-1>',double)

        ########## TAB 2 ##########
        self.book_count=Label(self.tab2,text='',font='verdana 14 bold')
        self.book_count.grid(row=0,column=0,pady=20,padx=10)
        self.mem=Label(self.tab2,text='',font='verdana 14 bold')
        self.mem.grid(row=1,column=0,pady=20,padx=10)
        self.total_issued=Label(self.tab2,text='',font='verdana 14 bold')
        self.total_issued.grid(row=2,column=0,pady=20,padx=10)

        cursorob.execute('select * from books')
        m=cursorob.fetchall()
        self.book_count.config(text='Total No. of Books: '+ str(len(m)))

        cursorob.execute('select * from member')
        mem=cursorob.fetchall()
        self.mem.config(text='No. of Members: '+ str(len(mem)))

        cursorob.execute('select * from books where status=1')
        tis=cursorob.fetchall()
        self.total_issued.config(text='Total Books Issued: '+str(len(tis)))
         
    
    def open_addpeople(self):
        ad=addbooks.addbook()
    def openam(self):
        member=addmember.mem()
    
    def search_book(self):
        value=self.entry.get()
        cursorob.execute('select * from books where bname like "{}%"'.format(value))
        bname=cursorob.fetchall()
        self.book_list.delete(0,END)
        for i in range(len(bname)):
            self.book_list.insert(i,str(bname[i][0])+'.'+bname[i][1])
    def book_issue(self):
        lbook=givebook.Issue()
    
    def sort_books(self):
        value=self.listchoice.get()
        if value==2:
            value=0
            cursorob.execute('select * from books where status={}'.format(value))
            m=cursorob.fetchall()
            self.book_list.delete(0,END)
            for i in range(len(m)):
                self.book_list.insert(i,str(m[i][0])+'.'+m[i][1])
        elif value==3:
            cursorob.execute('select * from books')
            m=cursorob.fetchall()
            self.book_list.delete(0,END)
            for i in range(len(m)):
                self.book_list.insert(i,str(m[i][0])+'.'+m[i][1])
        else:
            value=1
            cursorob.execute('select * from books where status={}'.format(value))
            m=cursorob.fetchall()
            self.book_list.delete(0,END)
            for i in range(len(m)):
                self.book_list.insert(i,str(m[i][0])+'.'+m[i][1])


class Issue(Toplevel):
    def __init__(self):
        Toplevel.__init__(self)

        self.title('Issue Book')
        self.geometry('650x650+500+100')
        self.resizable(False,False)

        global bid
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
        
        cursorob.execute('select * from books where book_id={}'.format(bid))
        m=cursorob.fetchall()
        current=str(m[0][0])+'.'+m[0][1]
        self.book_name=StringVar()
        bname=Label(bottomframe,text='Book Name:',font='arial 15 bold',fg='black',bg='lavender')
        bname.place(x=80,y=20)
        self.combo_bname=ttk.Combobox(bottomframe,textvariable=self.book_name,state='readonly')
        self.combo_bname['values']=book_list
        self.combo_bname.set(current)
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
            
  
def run():
    root=Tk() 
    lib=Main(root)
    #root.resizable(False,False)
    root.geometry('1350x750+100+20')
    root.title('Library Management')
    root.mainloop()

if __name__=='__main__':
    run()