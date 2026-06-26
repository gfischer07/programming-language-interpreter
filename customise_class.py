# Import the required Libraries
import tkinter as tk
from tkinter import font

# This is a class that will encapsulate everything to do with the customise popup
class Customise:
    # A tuple of fonts the user can use to customise the GUI
    fonts = (
        "Arial",
        "Times New Roman",
        "Courier New",
        "Verdana",
        "Helvetica",
        "Georgia",
        "Tahoma",
        "Comic Sans MS",
        "Lucida Sans Unicode",
        "Impact"
    )

    # A tuple of colours the user can use to customise the GUI
    colors = (
        "black",
        "white",
        "red",
        "green",
        "blue",
        "yellow",
        "gray",
        "orange",
        "purple",
        "brown"
    )

    def __init__(self):
        # Set the starting customisable values
        self.current_font = "Times New Roman"
        self.current_font_size = 15
        self.current_font_color = "white"
        self.current_console_color = "black"

        # Keep track of if a popup is open already so two can't be open at once
        self.popup_exists = False 
        # Keep track if the input field for font size has been interacted with yet
        self.field_selected = False

        # Declaring all the attributes that will be used later for consistency
        self.root = None
        self.popup = None
        self.console_text = None
        self.input_text = None
        self.selected_font = None
        self.selected_font_color = None
        self.selected_console_color = None

    # Function for setting the default
    def set(self, root, console_text, input_text):
        self.root = root
        self.console_text = console_text
        self.input_text = input_text

    # Function for opening the pop_up
    def open_popup(self):
        # Run the code for the popup if one isn't already open
        if not self.popup_exists:
            
            self.popup_exists = True # update the flag to show a popup is open

            # Create the popup window
            self.popup = tk.Toplevel(self.root)  # create a new window
            self.popup.title("Customise") # set the title of the window
            self.popup.geometry("500x100") # set the size of the window
            self.popup.config(bg="grey64") # set the background colour of the window
            self.popup.resizable(False, False) # prevent the window from being resized

            # Create frames
            top_frame = tk.Frame(self.popup, height=50, bg="grey64") # create a frame to store the customisable options on the top
            top_frame.pack(fill=tk.X, expand=True, side=tk.TOP) # pack the frame on the top
            bottom_frame = tk.Frame(self.popup, height=50, bg="grey64") # create a frame to store the exit buttons on the bottom
            bottom_frame.pack(fill=tk.X, expand=True, side=tk.BOTTOM) # pack the frame on the bottom

            # Register the input field validation function
            vcmd = self.root.register(self.input_validation)

            # Create the input field
            self.input_font_size = tk.Entry(
                top_frame, 
                font=("Times New Roman", 15), 
                width=10, bg="grey36", 
                validate="all",
                validatecommand=(vcmd, "%S", "%d", "%P") # set the validate command and pass through the character, action and new value
            )
            self.input_font_size.insert(0, "Font Size:") # set the placeholder value
            self.input_font_size.pack(padx=5, side=tk.LEFT)

            # Create the font drop down menu
            system_fonts = font.families() # get a list of the fonts the system has available
            options_font = ["Font:"] # create the list of options with the placeholder
            for i in self.fonts: 
                if i in system_fonts: options_font.append(i) # add each font from the fonts list if its available
            self.selected_font = tk.StringVar()
            self.selected_font.set(options_font[0]) # set the selected font to the placeholder value
            dropdown_font = tk.OptionMenu(top_frame, self.selected_font, *options_font) # create the font menu
            dropdown_font.config(bg="grey36", width=10, anchor=tk.W)
            dropdown_font.pack(padx=5, side=tk.LEFT)

            # Create the console colour dropdown menu
            options_console_color = list(self.colors) # create list from the colours tuple
            options_console_color.insert(0, "Console Colour:") # add the placeholder value
            self.selected_console_color = tk.StringVar()
            self.selected_console_color.set(options_console_color[0]) # set the selected console colour to the placeholder value
            dropdown_console_color = tk.OptionMenu(top_frame, self.selected_console_color, *options_console_color) # create the console colour menu
            dropdown_console_color.config(bg="grey36", width=15, anchor=tk.W)
            dropdown_console_color.pack(padx=5, side=tk.RIGHT)

            # Create the font colour dropdown menu
            options_font_color = list(self.colors) # create list from the colours tuple
            options_font_color.insert(0, "Font Colour:") # add the placeholder value
            self.selected_font_color = tk.StringVar()
            self.selected_font_color.set(options_font_color[0]) # set the selected font colour to the placeholder value
            dropdown_font_color = tk.OptionMenu(top_frame, self.selected_font_color, *options_font_color) # create the font colour menu
            dropdown_font_color.config(bg="grey36", width=15, anchor=tk.W)
            dropdown_font_color.pack(padx=5, side=tk.RIGHT)

            # Override the close icon
            self.popup.protocol("WM_DELETE_WINDOW", self.on_press_close)

            # Create and pack the apply and cancel buttons on the bottom frame
            apply_button = tk.Button(bottom_frame, text="Apply", command=self.on_press_apply, bg="grey36", width=25)
            apply_button.pack(padx=5, side=tk.LEFT)
            close_button = tk.Button(bottom_frame, text="Close", command=self.on_press_close, bg="grey36", width=25)
            close_button.pack(padx=5, side=tk.RIGHT)

    # Function that is called when the close button is pressed
    def on_press_close(self):
        self.popup_exists = False # update the flag so the program knows the program has been closed
        self.field_selected = False # update the flag for next time the popup is opened
        self.popup.destroy() # close the window

    # Function that is called when the apply button is pressed
    def on_press_apply(self):
        self.popup_exists = False # update the flag so the program knows the window is close
        self.field_selected = False # update the flag for next time the popup is opened

        # Update the global variables storing the customisable attributes by checking if the selected values are still their placeholder values
        try: self.current_font_size = int(self.input_font_size.get()) # check if the input is an integer to update the font if it is
        except: pass
        # If the selected font isnt the placeholder update the global font
        if self.selected_font.get() != "Font:": self.current_font = self.selected_font.get() 
        # If the selected font colour isnt the placeholder update the global font colour
        if self.selected_font_color.get() != "Font Colour:": self.current_font_color = self.selected_font_color.get() 
        # If the selected console colour isnt the placeholder update the global console colour
        if self.selected_console_color.get() != "Console Colour:": self.current_console_color = self.selected_console_color.get() 
        # Update the text areas with the new settings
        self.console_text.config(font=(self.current_font, self.current_font_size), bg=self.current_console_color, fg=self.current_font_color)
        self.input_text.config(font=(self.current_font, self.current_font_size), bg=self.current_console_color, fg=self.current_font_color)

        # Close the window
        self.popup.destroy()
    
    # Function that validates inputs for the font size
    def input_validation(self, char, action, new_value):
        if action == "-1": # if the action is focusing on the field set the flag to true and clear the field
            self.field_selected = True
            self.popup.after(0, self.clear_input) # this happens in the next cycle to prevent infinite recursion
            return True
        elif action == "0": # allow backspace actions
            return True
        elif new_value == "Font Size:" and not self.field_selected: # allow the placeholder value
            return True
        elif len(new_value) > 3: # don't allow inputs past 3 characters
            return False
        elif not char.isdigit(): # don't allow inputs that arent digits
            return False
        elif int(new_value) > 128: # don't allow numbers over 128
            return False
        else:
            return True 
    
    def clear_input(self):
        self.input_font_size.delete(0, tk.END)
