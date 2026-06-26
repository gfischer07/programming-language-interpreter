# Import the required Libraries
import tkinter as tk
from tkinter import scrolledtext
import customise_class, upload_file_class, scanner_class, parser_class, AST_printer_class, AST_interpreter_class
from exception_classes import *

# Create the root window
root = tk.Tk()

# Set the specifications of the tkinter window
root.geometry("810x405") # set the default window size at 810 by 405 pixels
root.minsize(810, 405) # prevent resizing less than 810 by 405 pixels
root.config(bg="grey64") # set the background colour of the window

# Initialise the required objects
customise = customise_class.Customise()
upload_file = upload_file_class.UploadFile()
scanner = scanner_class.Scanner()
parser = parser_class.Parser()
printer = AST_printer_class.Printer()
interpreter = AST_interpreter_class.Interpreter()

# Console frame 
console_frame = tk.Frame(root)
console_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5) # expand to fill avaliable space leaving 5 pixels of padding
console_frame.propagate(False) # prevent the frame from expanding to fit its children

# Scrolled text inside console frame for displaying output
console_text = scrolledtext.ScrolledText(
    console_frame,
    font=(customise.current_font, customise.current_font_size),
)
console_text.pack(fill=tk.BOTH, expand=True) # fill the console frame
console_text.config(state=tk.DISABLED, bg=customise.current_console_color, foreground=customise.current_font_color) # set the initial properties (disabled to prevent editing)

# Input bar frame 
input_bar = tk.Frame(root, height=50, bg="grey64") # this frame is created with a fixed height
input_bar.pack(fill=tk.X, side=tk.BOTTOM, padx=5, pady=5) # expand to fill horizontally
input_bar.propagate(False) # prevent the frame from expanding to fit its children

# Functions for buttons and key presses
def on_press_clear():
    interpreter.reset() # reset the interpreter environment
    console_text.config(state=tk.NORMAL)
    console_text.delete("1.0", tk.END)
    console_text.config(state=tk.DISABLED)

def on_press_run():
    # If a file has been uploaded run it
    if upload_file.uploaded_file:
        output(">> Running file: " + upload_file.file_name)
        source = upload_file.uploaded_file.read() # read the file
        upload_file.uploaded_file.seek(0) # go back to the start of the file

        # Try interpreting the code
        try:
            # Scanner
            tokens = scanner.scan(source)
            # Parser
            ast = parser.parse(tokens)
            # Interpreter
            interpreter.reset()
            interpreter.evaluate(ast)
            output(interpreter.output)
        # Take any errors as exceptions and output them to the console
        except InterpreterError as error:
            output(str(error))
    else:
        upload_file.uploaded_file = open("test.bafel")
        upload_file.file_name = "test.bafel"

def on_key_enter(event):
    string = input_text.get() # get the text in the input box
    input_text.delete(0, tk.END) # clear the input box
    output(">> "+string) # echo the users input for better usability
    # Code to run the interpreter on a single line basis
    # Try interpreting the code
    try:
        # Scanner
        tokens = scanner.scan(string)
        # Parser
        ast = parser.parse(tokens)
        # Interpreter
        interpreter.output = "" # reset the output
        interpreter.evaluate(ast)
        output(interpreter.output)
    # Take any errors as exceptions and output them to the console
    except SyntaxError as error:
        output("<SYNTAX ERROR> : " + error.message)
    except RuntimeError as error:
        output("<RUNTIME ERROR> : " + error.message)

def output(text):
    if text:
        console_text.config(state=tk.NORMAL)
        console_text.insert(tk.END, (text+"\n"))
        console_text.config(state=tk.DISABLED)

# Different buttons
customise_button = tk.Button(input_bar, text="Customise", bg="grey36", font=("Times New Roman", 15), command=customise.open_popup) # create the customise button
customise_button.pack(side=tk.LEFT, padx=5) # pack the button on the left side of the input bar

clear_button = tk.Button(input_bar, text="Clear", bg="grey36", font=("Times New Roman", 15), command=on_press_clear) # create the clear button
clear_button.pack(side=tk.LEFT, padx=5) # pack the button on the left side of the input bar to the right of the customise button

run_button = tk.Button(input_bar, text="Run File", bg="grey36", font=("Times New Roman", 15), command=on_press_run) # create the run button
run_button.pack(side=tk.RIGHT, padx=5) # pack the button on the right side of the input bar

upload_button = tk.Button(input_bar, text="Upload File", bg="grey36", font=("Times New Roman", 15), command=upload_file.open_popup) # create the upload button
upload_button.pack(side=tk.RIGHT, padx=5) # pack the button on the right side of the input bar to the left of the customise button

# Input field for entering text
input_text = tk.Entry(input_bar, font=(customise.current_font, customise.current_font_size), bg=customise.current_console_color, foreground=customise.current_font_color)
input_text.focus_set() # set focus to the entry field so the user can input text immediately
input_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5) # pack it to fill the remaining available space

# Binds the enter key to the input function
root.bind("<Return>", on_key_enter)

# Setting the attributes of the popup classes
customise.set(root, console_text, input_text)
upload_file.set(root, console_text)

# Start the window main loop
root.mainloop()