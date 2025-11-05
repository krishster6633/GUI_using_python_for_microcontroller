# Copyright 2021 <WeeW Stack >

# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation
# files(the "Software"), to deal in the Software without restriction,
# including without limitation the rights to use, copy, modify,
# merge, publish, distribute, sublicense, and/or sell copies of the
# Software, and to permit persons to whom the Software is furnished
# to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
# OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
# DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
# ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
# DEALINGS IN THE SOFTWARE.

# For more content visit the WeeW Stack Channel on YouTube

from tkinter import *
from tkinter import messagebox
import time
#import serial

class RootGUI():
    def __init__(self):
        '''Initializing the root GUI and other comps of the program'''
        self.root = Tk()
        self.root.title("Serial communication")
        self.root.geometry("600x440")
        self.root.config(bg="white")
        
# Class to setup and create the communication manager with MCU
class ComGui():
    def __init__(self, root, serial):
        '''
        Initialize the connexion GUI and initialize the main widgets 
        '''
        # Initializing the Widgets
        self.root = root
        self.keep_running = False  # Flag variable
        self.counter = 0  # To keep track of iterations
        self.serial = serial
        self.frame = LabelFrame(root, text="Com Manager",
                                padx=5, pady=5, bg="white")
        self.label_com = Label(
            self.frame, text="Available Port(s): ", bg="white", width=40, anchor="w")
        self.label_bd = Label(
            self.frame, text="Baude Rate(9600): ", bg="white", width=40, anchor="w")
        self.entry_label = Label(
            self.frame, text=" U - up,D - down,V - single step up,E - single step down :", bg="white", width=40, anchor="w")
        self.entry = Entry(self.frame)
        self.entry1_label = Label(
            self.frame, text=" Amplitude(0-2046):", bg="white", width=40, anchor="w")
        self.entry1 = Entry(self.frame)
        self.entry2_label = Label(
            self.frame, text=" Frequency:", bg="white", width=40, anchor="w")
        self.entry2 = Entry(self.frame)
        self.entry3_label = Label(
            self.frame, text=" No.of steps:", bg="white", width=40, anchor="w")
        self.entry3 = Entry(self.frame)
        self.iteration_label = Label(
            self.frame, text="Iteration: 0", bg="white", width=40, anchor="w")
        self.entry4_label = Label(
           self.frame, text= "*Double click the connect button" , bg="white", width=40, anchor="w")
        self.entry5_label = Label(
           self.frame, text= "Z=Z_walker or X=X_walker" , bg="white", width=40, anchor="w")
        self.entry5 = Entry(self.frame)
        #self.entry1 = Entry(root)
        
        # Setup the Drop option menu
        self.baudOptionMenu()
        self.ComOptionMenu()

        # Add the control buttons for refreshing the COMs & Connect and for sending data
        self.btn_refresh = Button(self.frame, text="Refresh",
                                  width=10,  command=self.com_refresh)
        self.btn_connect = Button(self.frame, text="Connect",
                                  width=10, state="disabled",  command=self.serial_connect)
        self.send_button = Button(self.frame, text="Send",
                                  width=10,command=self.send_data_serialport)
        self.start_button = Button(self.frame, text="Start",
                                  width=10,command=self.start_loop)
        self.stop_button = Button(self.frame, text="Stop",
                                  width=10,command=self.stop_loop)
    
        # Optional Graphic parameters
        self.padx = 20
        self.pady = 5

        # Put on the grid all the elements
        self.publish()
    
    def publish(self):
        '''
         Method to display all the Widget of the main frame
        '''
        self.frame.grid(row=0, column=0, rowspan=5,
                        columnspan=5, padx=10, pady=10)
        self.label_com.grid(column=1, row=2)
        self.label_bd.grid(column=1, row=3)

        self.entry_label.grid(row=8, column=1)
        self.entry.grid(row=8, column=2, padx=self.padx, pady=self.pady)

        self.entry1_label.grid(row=9, column=1)
        self.entry1.grid(row=9, column=2, padx=self.padx, pady=self.pady)

        self.entry2_label.grid(row=10, column=1)
        self.entry2.grid(row=10, column=2, padx=self.padx, pady=self.pady)

        self.entry3_label.grid(row=11, column=1)
        self.entry3.grid(row=11, column=2, padx=self.padx, pady=self.pady)
        
        self.entry4_label.grid(row=13, column=1)

        self.entry5_label.grid(row=7, column=1)
        self.entry5.grid(row=7, column=2, padx=self.padx, pady=self.pady)

        self.iteration_label.grid(row=12, column=1)
        
        self.drop_baud.grid(column=2, row=3, padx=self.padx, pady=self.pady)
        self.drop_com.grid(column=2, row=2, padx=self.padx)

        self.send_button.grid(column=3,row=7)
        self.btn_refresh.grid(column=3, row=2)
        self.btn_connect.grid(column=3, row=3)
        self.start_button.grid(column=3,row=10)
        self.stop_button.grid(column=3,row=11)

    def ComOptionMenu(self):
        '''
         Method to Get the available COMs connected to the PC
         and list them into the drop menu
        '''
        # Generate the list of available coms

        self.serial.getCOMList()

        self.clicked_com = StringVar()
        self.clicked_com.set(self.serial.com_list[0])
        self.drop_com = OptionMenu(
            self.frame, self.clicked_com, *self.serial.com_list, command=self.connect_ctrl)

        self.drop_com.config(width=10)

    def baudOptionMenu(self):
        '''
         Method to list all the baud rates in a drop menu
        '''
        self.clicked_bd = StringVar()
        bds = ["-",
               "300",
               "600",
               "1200",
               "2400",
               "4800",
               "9600",
               "14400",
               "19200",
               "28800",
               "38400",
               "56000",
               "57600",
               "115200",
               "128000",
               "256000"]
        self.clicked_bd .set(bds[0])
        self.drop_baud = OptionMenu(
            self.frame, self.clicked_bd, *bds, command=self.connect_ctrl)
        self.drop_baud.config(width=10)

    def connect_ctrl(self, widget):
        '''
        Mehtod to keep the connect button disabled if all the 
        conditions are not cleared
        '''
        print("Connect ctrl")
        # Checking the logic consistency to keep the connection btn
        if "-" in self.clicked_bd.get() or "-" in self.clicked_com.get():
            self.btn_connect["state"] = "disabled"
        else:
            self.btn_connect["state"] = "active"

    def com_refresh(self):
        print("Refresh")
        # Get the Widget destroyed
        self.drop_com.destroy()

        # Refresh the list of available Coms
        self.ComOptionMenu()

        # Publish the this new droplet
        self.drop_com.grid(column=2, row=2, padx=self.padx)

        # Just in case to secure the connect logic
        logic = []
        self.connect_ctrl(logic)
        
    
    def serial_connect(self):
    
        '''
        Method that Updates the GUI during connect / disconnect status
        Manage serials and data flows during connect / disconnect status
        '''
        if self.btn_connect["text"] in "Connect":
            # Start the serial communication
            self.serial.SerialOpen(self)

            # If connection established move on
            if self.serial.ser.status:
                # Update the COM manager
                self.btn_connect["text"] = "Disconnect"
                self.btn_refresh["state"] = "disable"
                #self.send_button["state"] = "active"
                self.drop_baud["state"] = "disable"
                self.drop_com["state"] = "disable"
                InfoMsg = f"Successful UART connection using {self.clicked_com.get()}"
                messagebox.showinfo("showinfo", InfoMsg)
                print(f"Com:{self.clicked_com.get()}")
                
            else:
                ErrorMsg = f"Failure to estabish UART connection using {self.clicked_com.get()} "
                messagebox.showerror("showerror", ErrorMsg)
        else:

            # Closing the Serial COM
            # Close the serial communication
            self.serial.SerialClose(self)

            InfoMsg = f"UART connection using {self.clicked_com.get()} is now closed"
            messagebox.showwarning("showinfo", InfoMsg)
            self.btn_connect["text"] = "Connect"
            self.btn_refresh["state"] = "active"
            self.drop_baud["state"] = "active"
            self.drop_com["state"] = "active"

    def send_data_serialport(self):
        '''Method to make a command for the ctrl btn send in such a way that the serial port could be used again and again just like arduino IDE
        '''
        self.serial.send_data(self)
           #once data is send move on
           #update the ctrl button
           #self.send_button["text"] = "send again"
          
        InfoMsg = f"Successful data transfer {self.entry.get()}"
        messagebox.showinfo("showinfo", InfoMsg)
           
        #else:
            #send data again 
            #self.serial.send_data(self)
            #self.send_button["text"] = "Send"
            #InfoMsg = f"Successful data transfer {self.entry.get()}"
           # messagebox.showinfo("showinfo", InfoMsg)             
    
    def update_display(self):
        self.iteration_label.config(text=f"Iteration: {self.counter}")

    def run_data_serialport(self):
        if self.keep_running:
            # Your serial data sending code here
            self.counter += 1
            self.update_display()  # Update the display with the current iteration
            self.stop_after_given_steps()  # Check if it's time to stop
            if self.keep_running:  # Only schedule next call if still running
                self.root.after(100, self.run_data_serialport)

    def start_loop(self):
        if not self.keep_running:  # Only start if not already running
            self.keep_running = True
            self.counter = 0  # Reset counter at start
            self.update_display()  # Update display
            self.run_data_serialport()  # Start the loop

    def stop_after_given_steps(self):
        b = self.entry3.get()
        n_times = int(b)
        if n_times == self.counter:
            self.keep_running = False

    def stop_loop(self):
        self.keep_running = False



if __name__ == "__main__":
    RootGUI()
    ComGui()
