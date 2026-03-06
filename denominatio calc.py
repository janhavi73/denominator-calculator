from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
root=Tk()
root.title("demonination calculator")
root.configure(bg="light blue")    
root.geometry("650x400")    
upload=Image.open("app_img.jpg")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)    
label=Label(root, image=image, bg="light blue")
label.place(x=180, y=20)
label1=Label(root, text="hey user, welcome to denomination counter application", bg="light blue")
label1.place(relx=0.5, y=340, anchor=CENTER)
def msg():
    MsgBox=messagebox.showinfo("alert, do you want to the the denominationcount?")
    if MsgBox=="ok":
        topwin()
button1=Button(root, text="lets get started", command=msg, bg="brown", fg="white")  
button1.place(x=260, y=360)
def topwin():
    top=Toplevel()
    top.title("denominator calculator")
    top.congigure(bg="light grey")
    top.geometry("600x350+50+50")
    label=Label(top, text="enter total amount", bg="light grey")
    entry=Entry(top)
    lb1=Label(top, text="here are some numbers of notes for each denomination", bg="light grey")
        
    l1=Label(top, text="2000", bg="light grey")
    l2=Label(top, text="500", bg="light grey")
    l3=Label(top, text="100", bg="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
def calculator():
    try:
        amount=int(entry.get())
        note2000=amount//2000
        amount%=2000
        note500=amount//500
        amount%=500
        note100=amount//100
        
        t1.delete(0,END)
        t2.delete(0,END)
        t3.delete(0,END)
        t1.insert(END, str(note2000))
        t2.insert(END, str(note500))
        t3.insert(END, str(note100))
    except ValueError:
        messagebox.showerror("error, please enter a valid number")



