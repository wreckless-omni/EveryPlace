#from tkinter import *
import tkinter as tk
from tkinter import colorchooser, font
from tkinter.constants import SEL_FIRST
from pathlib import Path
import os
from datetime import datetime

import Audio_Methods
from Audio_Methods import *


#break gui out into a sep file
#create relative file folder if none exists
#make a list file to save notes that load from a file folder at startup
#make the list write/sync as you type.
# write code to make a sound files folder and to write to that folder.
#make the font selections persist until toggled off !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#look into saving notes/files locally then to the cloud
# break functions/sections out into their own file

#file handling++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#check default file exists or create one
'''notes_folder_directory = Path("/notes")
os.makedirs(notes_folder_directory, exist_ok=True)

default_note_path = Path("/notes")

if not os.path.exists(default_note_path):
    os.makedirs(os.path.dirname(default_note_path), exist_ok=True)
    with open(default_note_path, 'w') as f:
        f.write("new note who dis?\n")

#load note file names
notes_filenames = []
for file_path in notes_folder_directory.iterdir():
    if file_path.is_file() and file_path.suffix == ".txt":
        notes_filenames.append(file_path.name) # Store just the filename'''


#new window
root = tk.Tk()
root.title("EveryPlace")
root.config(bg="black")
root.geometry("800x600")



#color picker
def pick_color():
   color_info = colorchooser.askcolor(title="Select Text Color")
   if color_info[1]:  # Check if a color was selected (hex_color_string is not None)
       hex_color = color_info[1]

       # Get the currently selected text range
       try:
           start_index = text_entry.index(tk.SEL_FIRST)
           end_index = text_entry.index(tk.SEL_LAST)

           # Create a unique tag name or use a generic one
           color_tag = f"selected_color_tag{pick_color.tag_counter}"
           pick_color.tag_counter+=1
           text_entry.tag_config(color_tag, foreground=hex_color)

           # Apply the tag to the selected text
           text_entry.tag_add(color_tag, start_index, end_index)

           # Optionally, remove the default selection highlight
           text_entry.tag_remove("sel", "1.0", tk.END)
       except tk.TclError:
           # No text is selected
           pass

pick_color.tag_counter = 0 # Initialize counter for unique tags


#font formatting
def bold_text():
    try:

        # removal statements
        if "bold_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        #  additive statements
        elif "italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)



        # Apply the new 'bold_tag' to the current selection
        else: text_entry.tag_add("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)
    except tk.TclError:
        # No text selected
        pass




def ital_text():
    try:

        #removal statements
        if "italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        #additive statements
        elif "bold_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)


        # Apply the new 'italic_tag' to the current selection
        else:
            text_entry.tag_add("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
    except tk.TclError:
        # No text selected
        pass

def size_text():
    try:
        #removal statements
        if "size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("default_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "bold_italic_size_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_italic_tag", tk.SEL_FIRST, tk.SEL_LAST)

        #additive statements
        elif "bold_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("bold_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("bold_size_tag", tk.SEL_FIRST, tk.SEL_LAST)

        elif "italic_tag" in text_entry.tag_names(SEL_FIRST):
            text_entry.tag_remove("italic_tag", tk.SEL_FIRST, tk.SEL_LAST)
            text_entry.tag_add("italic_size_tag", tk.SEL_FIRST, tk.SEL_LAST)



        # Apply the new 'size_tag' to the current selection
        else:
            text_entry.tag_add("size_tag", tk.SEL_FIRST, tk.SEL_LAST)
    except tk.TclError:
        # No text selected
        pass

def add_note():
    now = datetime.now()
    current_date = now.strftime("%Y-%m-%d_%H-%M-%S")
    new_note_module = tk.Button(selection_frame, width=25, height=5, text= current_date)
    new_note_module.pack(side="top", padx=5, pady=5)
    #creat new file for each one added

#audio Recorder
def record_file():
     Audio_Methods.Recording_Methods.recording()



#top menu creation
top_bar = tk.Menu(root)
root.config(menu=top_bar)

#toolbar menu creation
tool_bar = tk.Frame(root, relief="flat", bd=2)
tool_bar.pack(fill="x", pady=2)
tool_bar.columnconfigure(0, weight=1)



#file menu buttons
file_menu = tk.Menu(top_bar, tearoff=0)
file = tk.Menu(top_bar, tearoff = 0)
top_bar.add_cascade(label ='File',menu = file)
file.add_command(label ='New File', command = None)
file.add_command(label ='Open...', command = None)
file.add_command(label ='Save', command = None)
file.add_separator()
file.add_command(label ='Exit', command = root.destroy)


#tool menu buttons++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#Record Button
record_button = tk.Button(tool_bar, width="7",height="1",bg="red",text="record", command= record_file)
record_button.grid(row = 0,column = 0,padx=10, pady=2, sticky=tk.E)

#font  buttons
bold_button = tk.Button(tool_bar, width="7",height="1",text="B", command= bold_text)
bold_button.grid(row = 0,column=1,padx=10, pady=2, sticky=tk.E)

ital_button = tk.Button(tool_bar, width="7",height="1",text="I", command= ital_text)
ital_button.grid(row = 0,column=2,padx=10, pady=2, sticky=tk.E)

size_button = tk.Button(tool_bar, width="7",height="1",text="Ss", command= size_text)
size_button.grid(row = 0,column=3,padx=10, pady=2, sticky=tk.E)

color_button = tk.Button(tool_bar, text="Pick Color", command= pick_color)
color_button.grid(row = 0,column=4,padx=10, pady=2, sticky=tk.E)

#sidebar++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
selection_frame = tk.Frame(root, width=200,height=200, bg="gray15")
selection_frame.pack(padx=5, pady=5,side="left", fill="y")

#add note button
add_note_button = tk.Button(selection_frame, bg = "DeepSkyBlue2",text="Add Note", command = add_note)
add_note_button.pack(side="top", padx=5, pady=5)


#note button----------------------------------------------------------------------------------------------------
now = datetime.now()
current_date = now.strftime("%Y-%m-%d_%H-%M-%S")
note_module = tk.Button(selection_frame, width=25, height=5, text = current_date)
note_module.pack(side="top", padx=5, pady=5)

#header--------------------------------------------------------------------------------------------------------
header = tk.Entry(root, font=("Helvetica", 20, "bold"), bg="gray20",fg="red",width=40, relief=tk.SOLID)
header.pack(side="top", padx=5, pady=5)
header.insert(0, current_date)

#text entry------------------------------------------------------------------------------------------------------------
text_entry = tk.Text(root,wrap="word",font=("Helvetica",12), bg = "gray30",fg= "white",width=600, height=800 )
text_entry.pack(side="top", padx=5, pady=5)

#Text tags----------------------------------------------------------------------------------------------------
text_entry.tag_config("bold_tag", font=("Helvetica", 12, "bold"))
text_entry.tag_config("italic_tag", font=("Helvetica", 12, "italic"))
text_entry.tag_config("size_tag", font=("Helvetica", 20))
text_entry.tag_config("bold_italic_tag", font=("Helvetica", 12, "bold italic"))
text_entry.tag_config("italic_size_tag", font=("Helvetica", 20, "italic"))
text_entry.tag_config("bold_size_tag", font=("Helvetica", 20, "bold"))
text_entry.tag_config("bold_italic_size_tag", font=("Helvetica", 20, "bold italic"))
text_entry.tag_config("default_tag", font=("Helvetica", 12))




root.mainloop()