from tkinter import *
import tkinter as tk
from tkinter import colorchooser
from ttkbootstrap.dialogs.dialogs import FontDialog
from Audio_Methods import *


#new window
root = tk.Tk()
root.title("EveryPlace")
root.config(bg="black")
root.geometry("800x600")

# fix font color overwrite write code to make a sound files folder and to write to that folder.
# also figure out how color pciker works as well as find a way to combine it with the font picker
# break functions/sections out into their own files

#color picker
def pick_color():
    color_code = colorchooser.askcolor(title="Choose color")
    if color_code[1]:  # If a color was selected
        text_entry.config(fg=color_code[1])

#font picker
def open_font():
    #Define font dialog
    fd = FontDialog()
    # show the box
    fd.show()
    #
    text_entry.config(font=fd.result)

#audio Recorder
def record_file():
    recorder1 = Audio_Methods()
    recorder1.recording()


#top menu creation
top_bar = tk.Menu(root)
root.config(menu=top_bar)

#toolbar menu creation
tool_bar = tk.Frame(root, relief="flat", bd=2)
tool_bar.pack(fill="x", pady=2)
tool_bar.columnconfigure(0, weight=1)



#file menu buttons
file_menu = Menu(top_bar, tearoff=0)
file = Menu(top_bar, tearoff = 0)
top_bar.add_cascade(label ='File',menu = file)
file.add_command(label ='New File', command = None)
file.add_command(label ='Open...', command = None)
file.add_command(label ='Save', command = None)
file.add_separator()
file.add_command(label ='Exit', command = root.destroy)


#tool menu buttons++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#Record Button
button1 = tk.Button(tool_bar, width="7",height="1",bg="red",text="record", command= record_file)
button1.grid(row = 0,column = 0,padx=10, pady=2, sticky=tk.E)

#font chooser button
font_button = tk.Button(tool_bar, width="7",height="1",text="font", command= open_font)
font_button.grid(row = 0,column=1,padx=10, pady=2, sticky=tk.E)

color_button = tk.Button(tool_bar, text="Pick Color", command=pick_color)
color_button.grid(row = 0,column=2,padx=10, pady=2, sticky=tk.E)

#sidebar++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
selection_frame = tk.Frame(root, width=200,height=200, bg="gray15")
selection_frame.pack(padx=5, pady=5,side="left", fill="y")

#add note button
add_note_button = Button(selection_frame, bg = "DeepSkyBlue2",text="Add Note", command = None)
add_note_button.pack(side="top", padx=5, pady=5)


#note button
note_module = Button(selection_frame, width=25, height=5, text = '1')
note_module.pack(side="top", padx=5, pady=5)

#text entry------------------------------------------------------------------------------------------------------------
text_entry = Text(root, bg = "gray30",fg= "white",width=600, height=800 )
text_entry.pack(side="top", padx=5, pady=5)

#display menu bar
#root.config(menu = top_bar)
root.mainloop()