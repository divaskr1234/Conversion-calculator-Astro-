import numpy as np
import astropy.units as apu
import tkinter as tk
import tkinter.ttk as ttk


Units = {
    "Distance" : {       
        "Meters (m)": apu.m,
        "Kilometers (km)": apu.km,
        "Parsecs (pc)": apu.pc,
        "Kiloparsecs (kpc)": apu.kpc,
        "Megaparsecs (Mpc)": apu.Mpc,
        "Light Years (lyr)": apu.lyr,
        "Astronomical Units (au)": apu.au
        },
    "Mass" : {
        "Grams (g)" : apu.g,
        "Kilograms (kg)" : apu.kg,
        "Tonne (T)" : apu.tonne,
        "Earth Mass (EM)" : apu.earthMass,
        "Jupiter Mass (JM)" : apu.jupiterMass,
        "Solar Mass (SM)" : apu.solMass,
        },
    "Luminosity" : {
        "Solar Luminosity (SL)" : apu.solLum,
        "Ergs/s" : apu.erg/apu.s,
        "Watts (W)" : apu.W,
        }
}


# make a function to do the mode switching
def mode_switch(event):
    select_mode = mode_selection.get()                                  # this is to create a variable for when the mode is selected in the drop down

    new_set = list(Units[select_mode].keys())                           # This creates a new list with the units from the selected mode

    menu_input.config(values=new_set)                                   # switches the values for the input and output to the new set of units
    menu_output.config(values=new_set)

    input_var.set(new_set[0])
    output_var.set(new_set[1])


# this function is to get the user input, read it and match the correct unit to what the user has picked, convert it via the button, and then spit out the output in the desired units


def conversion():
    try:
        mode = mode_selection.get()
        input_block = float(user_input.get())   # convert to a float so python can read this and use numbers for calculations
        from_unit = input_var.get()             # gathers the info of which is the chosen input variable
        to_unit = output_var.get()              # gathers the info of which is the chosen output variable
        from_astropy = Units[mode][from_unit]  # matches the unit to the from_unit variable
        to_astropy = Units[mode][to_unit]
        
        # convert the units and do calculations
        init_val = input_block * from_astropy   # the initial value which is the input of the person multiplied by the chosen conversion units
        final_val = init_val.to(to_astropy)     # astrophy function .to() automatically converts into the chosen output units

        user_output.config(text=f'{final_val.value:.10}')  # makes sure to change the value in the output box to a new value when updated

    except ValueError:
        user_output.config(text='Invalid Entry')     # if there is nothing in the input (which returns a value error), it will show invalid entry
    

# --------------------------------------------------------------------------------------------------------------------- #

root = tk.Tk()                                          # initializes the window to be created
root.title("Conversion Table Application")              # gives a title to the window
root.geometry("800x150")                                # size of the window that is opened

mode_selection = ttk.Combobox(root, values=["Distance", "Mass", "Luminosity"], state="readonly")      # Combobox is used to create a nice dropdown box, adding the values of our unit options and putting it in a read only state
mode_selection.set("Distance")                                          # sets the default option to the first unit (Distance)
mode_selection.pack(side='top', anchor='w', padx=10, pady=10)           
mode_selection.bind("<<ComboboxSelected>>", mode_switch)                # .bind is used to connect the selected combobox option with the function we defined above for mode_switch

# Frame code #

tk.Label(text="Distance Units", font='Arial', justify="center").pack(side='top')


left_frame = ttk.Frame(root)                             # this creates a frame that can group widgets that use the called frames
left_frame.pack(side='left', pady=10)

right_frame = ttk.Frame(root)
right_frame.pack(side='right', pady=10)

# User Input code #

user_input = tk.Entry(left_frame, text='0.0', width=20, bg='white')
user_input.pack(side='left', padx=20)
input_var = tk.StringVar(root)
input_var.set("Meters (m)")
menu_input = ttk.Combobox(left_frame, textvariable=input_var, values=list(Units["Distance"].keys()), state='readonly')             # combobox creates an option menu, similar to the tk.options
menu_input.config(width=20)
menu_input.pack(side='left', padx=20)

# Conversion Button: #

conversion_button = tk.Button(root, text='Convert', width=10, bg='white', command=conversion, font=('Arial', 10, 'bold'), justify="center")
conversion_button.pack(side='left', expand=True, padx=10)

# Output code after conversion #

user_output = tk.Label(right_frame, text='0.0', width=20, anchor='w', bg='white', )
user_output.pack(side='left', padx=20)
output_var = tk.StringVar(root)
output_var.set('Kilometers (km)')
menu_output = ttk.Combobox(right_frame, textvariable=output_var, values=list(Units["Distance"].keys()), state='readonly')   
menu_output.config(width=20)
menu_output.pack(side='left', padx=20)

root.mainloop()
