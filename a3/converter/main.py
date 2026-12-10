from tkinter import *

#Set variable
miles = 0
kilometers = 0

# Setup window

root = Tk()
root.title("Miles to Kilometers")
root.geometry("500x200")
root.config(padx=30, pady=30)

instructions = Label(root, text="Write the number of miles you want \n to convert to kilometers, then press submit.")
instructions.pack()

num = Entry(root)
num.pack()

#functions

def getMiles():
    global miles
    try:        
        answer.config(text = "")
        miles = float(num.get())
        return True
    
    except ValueError:
        answer.config(text = "Incorrect value, numbers only.")
        return False


def convert():
    global kilometers
    kilometers = miles * 1.609344

def display():
    answer.config(text = f" {miles:.2f} miles is equal to {kilometers:.2f} kilometers ")

def combined():
    getMiles()
    if getMiles() == True:
        convert()
        display()
        num.delete(0, END)

#Return to window setup

submit = Button(root, text="Submit", command=combined)
submit.pack()

answer = Label(root)
answer.pack()



root.mainloop()

