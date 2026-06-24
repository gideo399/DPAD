from tkinter import * # it import the tk library into the codebase 
from tkinter.ttk import *  # it is just a widget we will be using 


root = Tk() # This represent the top execution thread . Code only runs from gere 
label  = Label(root, text ="Hello world" )  # this also state the first widget the root and the the text value 

hi =  Label(root, text= " WHat is the news here ")
hi.pack()

label.pack() # it wrap the whole widget unto the parent 
root.mainloop() # the is the last line and code is not going to run without showing it 
