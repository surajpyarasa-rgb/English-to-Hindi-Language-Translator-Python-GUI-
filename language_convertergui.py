import tkinter as tk
from tkinter import *
from googletrans import Translator
import threading

# Initialize the translator
translator = Translator()

# Function to clear both text areas
def clearAll():
    text1_field.delete(1.0, END)
    text2_field.delete(1.0, END)

# Synchronous function to perform translation
def perform_translation(input_text):
    try:
        translated = translator.translate(input_text, src='en', dest='hi')
        return translated.text
    except Exception as e:
        return f"Error: {str(e)}"

# Function to run translation in a separate thread
def run_translation(input_text, callback):
    def thread_func():
        result = perform_translation(input_text)
        root.after(0, lambda: callback(result))
    
    threading.Thread(target=thread_func, daemon=True).start()

# Translate button handler
def translate():
    input_text = text1_field.get("1.0", "end").strip()
    if not input_text:
        text2_field.delete(1.0, END)
        text2_field.insert(END, "Error: Please enter text to translate.")
        return

    text2_field.delete(1.0, END)
    text2_field.insert(END, "Translating...")

    run_translation(input_text, update_output)

# Update output field
def update_output(result):
    text2_field.delete(1.0, END)
    text2_field.insert(END, result)

# GUI setup
root = Tk()
root.configure(background="light green")
root.geometry("500x400")
root.title("English to Hindi Translator")

# Labels
headlabel = Label(root, text="English to Hindi Translator", fg="black", bg="red")
label1 = Label(root, text="English Text", fg="black", bg="dark green")
label2 = Label(root, text="Hindi Text", fg="black", bg="dark green")

headlabel.grid(row=0, column=0, columnspan=2, pady=10)
label1.grid(row=1, column=0, padx=10, pady=10, sticky="e")
label2.grid(row=3, column=0, padx=10, pady=10, sticky="e")

# Text areas
frame1 = Frame(root)
text1_field = Text(frame1, height=5, width=30, font="lucida 13")
scroll1 = Scrollbar(frame1, orient=VERTICAL, command=text1_field.yview)
text1_field.configure(yscrollcommand=scroll1.set)
text1_field.pack(side=LEFT)
scroll1.pack(side=RIGHT, fill=Y)
frame1.grid(row=1, column=1, padx=10, pady=10)

frame2 = Frame(root)
text2_field = Text(frame2, height=5, width=30, font="lucida 13")
scroll2 = Scrollbar(frame2, orient=VERTICAL, command=text2_field.yview)
text2_field.configure(yscrollcommand=scroll2.set)
text2_field.pack(side=LEFT)
scroll2.pack(side=RIGHT, fill=Y)
frame2.grid(row=3, column=1, padx=10, pady=10)

# Buttons
button1 = Button(root, text="Translate to Hindi", bg="red", fg="black", command=translate)
button1.grid(row=2, column=1, pady=10)
button2 = Button(root, text="Clear", bg="red", fg="black", command=clearAll)
button2.grid(row=4, column=1, pady=10)

# Start GUI
root.mainloop()
