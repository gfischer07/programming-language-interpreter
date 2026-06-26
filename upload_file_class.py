# Import the required Libraries
import tkinter as tk

# This is a class that will encapsulate everything to do with the customise popup
class UploadFile:
    # A tuple storing the forbidden characters in filenames
    banned = ("<", ">", ":", "\"", "/", "\\", "|", "?", "*")

    def __init__(self):    
        # Keep track of if a popup is open already so two can't be open at once
        self.popup_exists = False 

        # Declaring all the attributes that will be used later for consistency
        self.root = None
        self.popup = None
        self.uploaded_file = None
        self.input_file = None
        self.console = None
        self.file_name = None

    # Function for setting the default
    def set(self, root, console):
        self.root = root
        self.console = console

    # Function for opening the pop_up
    def open_popup(self):
        # Run the code for the popup if one isn't already open
        if not self.popup_exists:
            
            self.popup_exists = True # update the flag to show a popup is open

            # Create the popup window
            self.popup = tk.Toplevel(self.root)  # create a new window
            self.popup.title("Upload File") # set the title of the window
            self.popup.geometry("500x50") # set the size of the window
            self.popup.config(bg="grey64") # set the background colour of the window
            self.popup.resizable(False, False) # prevent the window from being resized

            # Create and pack the upload and cancel buttons on the bottom frame
            close_button = tk.Button(self.popup, text="Close", command=self.on_press_close, bg="grey36", width=10)
            close_button.pack(padx=5, side=tk.RIGHT)
            apply_button = tk.Button(self.popup, text="Upload", command=self.on_press_upload, bg="grey36", width=10)
            apply_button.pack(padx=5, side=tk.RIGHT)

            # Register the input field validation function
            vcmd = self.root.register(self.input_validation)

            # Create and pack the entry 
            self.input_file = tk.Entry(
                self.popup, 
                font=("Times New Roman", 15),
                bg="grey36",
                validate="key",
                validatecommand=(vcmd, "%S", "%d") # set the validate command and pass through the character and action
            )
            self.input_file.pack(padx=5, side=tk.LEFT, fill=tk.X, expand=True)

            # Override the close icon
            self.popup.protocol("WM_DELETE_WINDOW", self.on_press_close)

    # Function that is called when the close button is pressed
    def on_press_close(self):
        self.popup_exists = False # update the flag so the program knows the program has been closed
        self.popup.destroy() # close the window

    # Function that is called when the upload button is pressed
    def on_press_upload(self):
        file_name = self.input_file.get() # fetch the file name input by the user

        # If the user doesn't enter anything set the uploaded file to None
        if file_name == "": self.uploaded_file = None
        # If the file isn't a .bafel file report the error
        elif file_name[-6:] != ".bafel":
            self.console.config(state=tk.NORMAL)
            self.console.insert(tk.END, ("<ERROR> : UPLOADED FILE MUST BE A .bafel FILE\n"))
            self.console.config(state=tk.DISABLED)
        # Otherwise try to open it
        else:
            # Try to open the file the user has input
            try:
                self.uploaded_file = open(file_name)
                # Output to the console letting the user know a file was successfully uploaded and store the file name
                self.file_name = file_name
                self.console.config(state=tk.NORMAL)
                self.console.insert(tk.END, (">> Successfully uploaded file: \""+file_name+"\"\n"))
                self.console.config(state=tk.DISABLED)
            # If that fails alert the user in the console
            except:
                self.console.config(state=tk.NORMAL)
                self.console.insert(tk.END, ("<ERROR> : COULD NOT FIND FILE WITH NAME: \""+file_name+"\"\n"))
                self.console.config(state=tk.DISABLED)

        # Then close the window
        self.popup_exists = False # update the flag so the program knows the window is closed
        self.popup.destroy() # close the window
    
    # Function that validates inputs for the file to upload
    def input_validation(self, char, action):
        if action == "0": # allow backspace actions
            return True
        elif char in self.banned:
            return False
        else:
            return True