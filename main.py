from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename
Window = Tk()
Window.title("Text Editor")
Window.geometry("600x500")
Window.rowconfigure(0,minsize=800,weight=1)
Window.columnconfigure(1,minsize = 800,weight = 1)

def openfile():
    filepath = askopenfilename(filetypes =[("Text Files","*.txt"),("All Files","*.*")])
    if not filepath:
        return
    txt_edit.delete(1.0,END)
    with open(filepath,"r")as inputfile:
        Text = inputfile.read()
        txt_edit.insert(END,Text) 
        inputfile.close()
    Window.title(f"Text Editor - {filepath}")

def SaveFile():
    filepath = asksaveasfilename(defaultextension="txt",filetypes=[("Text Files","*.txt"),("All Files","*.*")])
    if not filepath:
        return
    with open(filepath,"w")as outputfile:
        text = txt_edit.get(1.0,END)
        outputfile.write(text)
    Window.title(f"Text Editor - {filepath}")
    
txt_edit = Text(Window)
fr_buttons = Frame(Window,relief= RAISED,bd = 2)
buttonopen = Button(fr_buttons,text="open",command = openfile)
buttonsave = Button(fr_buttons,text= "Save As",command = SaveFile)
buttonopen.grid(row = 0,column = 0,sticky= "ew",padx= 5,pady=5)
buttonsave.grid(row=1,column=0,sticky="ew",padx=5)
fr_buttons.grid(row = 0,column = 0,sticky ="ns")
txt_edit.grid(row=0,column=1,sticky="ew")
Window.mainloop()