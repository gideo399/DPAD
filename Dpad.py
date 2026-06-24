import tkinter as tk 
from tkinter import font


root = tk.Tk()
# size of the text editor screen 
root.geometry("600x400")

# Display the name of the text editor at the right top
root.title("DPAD" )

#use  a logo for the text editor  at the right corner 

app_icon = tk.PhotoImage(file="image.png")

root.iconphoto(False, app_icon)


toolbar = tk.Frame(root)
toolbar.pack(fill="x")

##The main text area 
text_area = tk.Text(root)
text_area.pack()

# Function for bold
def make_bold():
    text_area.tag_add("bold", "sel.first", "sel.last")

#Function make itallics 
def make_itallics():
    text_area.tag_add("itallic", "sel.first", "sel.last")

## buttons like 


first_button = tk.Button(toolbar, text="B",width= 2, height=1, command=make_bold)
first_button.pack(side="left")

second_button = tk.Button(toolbar, text="I", width=2, height=1, command=make_itallics)
second_button.pack(side="left")

# Bold font
bold_font = font.Font(text_area, text_area.cget("font"))
bold_font.configure(weight="bold")

text_area.tag_configure("bold", font=bold_font)

#Itallics font
# Italic font
itallics_font = font.Font(text_area, text_area.cget("font"))
itallics_font.configure(slant="italic")

text_area.tag_configure("itallic", font=itallics_font)



# the function allocated to each of the following text editors 









root.mainloop()