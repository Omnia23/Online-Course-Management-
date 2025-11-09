from tkinter import *


# window Functions
window = Tk()
window.title("First GUI Application")
#window.geometry("700x300")
window.config(background = "#faf1d4")

# photo = PhotoImage(file= 'cry.png')
#
#
# #label Functions
# label = Label(window, text = "Help , help, iam poor !", fg = "#042963" , bg = "#faf1d4",
#               font=("Arial", 15, "bold"),
#               relief = "sunken", bd = 15,
#               image = photo , compound = 'bottom')
# label.pack()
#
# # Button Functions
# count  = 1
# def click():
#     global count
#     print(count)
#     count += 1
# button = Button(window , text = "click me!",
#                 command = click,
#                 font = ("comic sans" , 25), fg = "#042963" , bg = "#6a727d" ,
#                 activebackground= "#6a727d", activeforeground= "#042963")
# button.pack()
#
# # Entry Functions
#
# def submit():
#     description = entry.get()
#     print(f"Description : {description}")
#     #entry.config(state = 'disabled')
#
# def delete():
#     entry.delete(0, END)
# def BackSpace():
#     entry.delete(len(entry.get()) - 1, END)
# entry = Entry(window,
#               font=("Arial", 25, "bold"),
#               fg ="#042923" , bg = "#6a727d")
# entry.insert(0, 'Help!')
# entry.pack( side = "left")
# submit_button = Button(window, text = "Submit",font = ("Consolas", 15, "bold"),
#                        fg="black" , command=submit)
# submit_button.pack(side = "right")
#
# delete_button = Button(window, text = "Delete",font = ("Consolas", 15, "bold"),
#                        fg="black" ,command= delete)
# delete_button.pack(side = "right")
#
# backspace_button = Button(window, text = "BackSpace",font = ("Consolas", 15, "bold"),
#                           fg="black", command=BackSpace)
# backspace_button.pack(side = "right")
#
# #check button functions
#
# reply = StringVar()
# def rep():
#     if reply.get() == "of course!":
#         print("good girl!")
#     else:
#         print("you are strong!")
#
# photo = PhotoImage(file = 'strong.png')
# check_button = Checkbutton(window, text = "Are you strong independent woman?",
#                            font=("Consolas", 15), fg = "#a83256", bg = "#d4c5c9" ,
#                            command=rep ,
#                            variable = reply,
#                            onvalue="of course!",offvalue="no iam crying!",
#                            activeforeground='#a83256',activebackground= "#d4c5c9",
#                            image = photo , compound = 'right',
#                            )
#
# check_button.pack(side = 'left')

# radio buttons functions
#
# def order():
#     print(f"you have ordered {food[x.get()]}")
# x = IntVar()
# food = ["pizza" , "pasta" , "fried chicken"]
# pizza_image = PhotoImage(file ='images/pizza.png')
# pasta_image = PhotoImage(file ='images/creep.png')
# chicken_image = PhotoImage(file ='images/fried chiken.png')
#
# images = [pizza_image, pasta_image, chicken_image]
# for i in range(len(food)):
#     radio_button = Radiobutton(window, text = food[i],
#                                variable = x, value = i,
#                                padx = 10 , pady = 15,
#                                font =("impact", 20), fg ="#a83256",
#                                image =images[i], compound='left',
#                                indicatoron=False, width = 200,
#                                command = order
#                                )
#     radio_button.pack()

def click():
    new_window = Tk()
    window.destroy()
button1 = Button(window, text="click me!", font=("Arial", 15) , command=click)
button1.pack(side = 'top')

window.mainloop()