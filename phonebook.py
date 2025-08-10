from tkinter import*
from tkinter.ttk import*
from tkinter import messagebox




def showinfo(event):
    newwindow = Tk()
    index = listbox.curselection()
    if index:
        name = listbox.get(index)
        values = dic[name]
        address = values[0]
        mobile = values[1]
        email = values[2]
        birthday = values[3]

        display = "Name: "+name+"\n"+"Address: "+address+"\n"+"Mobile Number: "+mobile+"\n"+"Email: "+email+"\n"+"Birthday: "+ birthday
        infolabel = Label(newwindow, text = display)
        infolabel.pack()



root = Tk()
label  = Label(root, text ="my adress book")

label.grid(row = 0, column=0,padx=15,pady=15)

openbtn = Button(root, text = "Open", )
openbtn.grid(row = 0, column=1 , padx = 15)

listbox = Listbox(root, width = 50)
listbox.grid(row=1,column=0)
listbox.bind("<<ListboxSelect>>",showinfo)

name = Label(root, text = "name")
name.grid(row = 1, column = 1)

Address = Label(root, text = "Address")
Address.grid(row=2, column=1)

mobile = Label(root, text ="Mobile")
mobile.grid(row=3, column=1)


email = Label(root, text = "Email")
email.grid(row=4, column=1)

Birthday = Label(root, text = "birthday")
Birthday.grid(row=5,column=1)

dic = {}


def clear():
    nameentry.delete(0,END)
    addressentry.delete(0,END)
    emailentry.delete(0,END)
    mobileentry.delete(0,END)
    birthdayentry.delete(0,END)



def add():
    global dic
    


    name = nameentry.get()
    if name != "":
        if name not in dic.keys():
            listbox.insert(END,name)
        dic[name] = (addressentry.get(), mobileentry.get(), emailentry.get(), birthdayentry.get())
        print(dic)
        clear()
    else:
        message = messagebox.showerror("Error", "No name provided")


    
nameentry = Entry(root, width = 15)
nameentry.grid(row = 1, column=2)

addressentry = Entry(root, width = 15)
addressentry.grid(row = 2, column=2)

mobileentry = Entry(root, width = 15)
mobileentry.grid(row = 3, column=2)

emailentry = Entry(root, width = 15)
emailentry.grid(row = 4, column = 2)

birthdayentry = Entry(root, width = 15)
birthdayentry.grid(row = 5, column=2)




savebtn = Button(root, text  ="save")
editbtn = Button(root, text ="Edit")
deletebtn = Button(root, text = "Delete")

addbtn = Button(root, text = "Add/Update", command = add)


savebtn.grid(row = 6, column=0)
editbtn.grid(row = 8, column=0)
deletebtn.grid(row = 7, column=0)
addbtn.grid(row = 6, column=2)







root.mainloop()