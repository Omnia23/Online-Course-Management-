from models import *
from tkinter import *
from Functions import *

c1 = Course("Python for Beginners" ,"Learn the basics of Python programming including variables, loops, functions, and data structures. Perfect for students with no prior coding experience,",
            25 , "50$")
c2 = Course("Machine Learning Fundamentals", "Introduction to supervised and unsupervised machine learning algorithms, model evaluation, and real-world applications.",
            60 , "200$")
c3 = Course("Data Analysis with Pandas" , "Hands-on course to analyze, clean, and visualize data using Python libraries such as Pandas and Matplotlib",
            40 , "120$")
courses.append(c1)
courses.append(c2)
courses.append(c3)
window = Tk()

apply_default_arguments(window)
intro_frame = Frame(window , bg =APP_BG)
intro_frame.pack(expand = True)

options = ["Student", "Manager" , "Instructor", "Mentor"]

def Explore():
    new_window = Toplevel(window)

    apply_default_arguments(new_window)

    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill="both")

    lab = Label(fm, text="The System introduces courses in tracks",
                font=('impact', 30), bg=APP_BG, fg='#590459')
    lab.pack(side='top', pady=20)

    for course in courses:
        card = Frame(fm, bg="#f5b5eb", bd=2, relief="groove")
        card.pack(pady=10, padx=20, fill="x")

        title = Label(card, text=course.Title,
                      font=('Arial', 18, "bold"),
                      bg="#f5b5eb", fg="#4a148c", anchor="w")
        title.pack(fill="x", padx=10, pady=5)

        desc = Label(card, text=course.Description,
                     font=('Arial', 14),
                     bg="#f5b5eb", anchor="w", justify="left")
        desc.pack(fill="x", padx=10)

        details = Label(card, text=f"Hours: {course.Hours} | Price: {course.Price}",
                        font=('Arial', 12),
                        bg="#f5b5eb", fg="gray20", anchor="w")
        details.pack(fill="x", padx=10, pady=5)


# Explore button --------
label = Label(intro_frame, text=
        "🌟Welcome to the Course Management System – Learn, Grow, Succeed!🌟",
              fg='#1c031c', bg=APP_BG,
              font = ('Fira Sans', 20), pady = 20 ,padx = 20)
label.grid(row=0, column=0, columnspan=2, pady=10)
explore = Button(intro_frame, text="✨ Explore more ✨",
                 fg='white', bg='#45193d', font=('Arial', 12, 'bold'),
                 command=Explore,
                 activebackground='#45193d',
                 activeforeground='white',
                 relief="flat", width=17, height=2, cursor="hand2")
explore.grid(row=1, column=0, columnspan=2, pady=10)
#---------------------------------------------------------------

#Register buttons
x = StringVar()
y = StringVar()
def order_reg():
    new_window = Toplevel(window)
    apply_default_arguments(new_window)

    if x.get() == "Student":
        reg_as_student(new_window)
    elif x.get() == "Manager":
        reg_as_manager(new_window)
    elif x.get() == "Instructor":
        reg_as_instructor(new_window)
    elif x.get() == "Mentor":
        reg_as_mentor(new_window)
    else:
        print("Huh?!")

def order_sign():
    win = Toplevel(window)
    apply_default_arguments(win)

    if y.get() == "Student":
         sign_as_student(win)
    elif y.get() == "Manager":
        sign_as_manager(win)
    elif y.get() == "Instructor":
        sign_as_instructor(win)
    elif y.get() == "Mentor":
        sign_as_mentor(win)
    else:
        print("Huh?!")

def reg_action():
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg =APP_BG)
    fm.pack(expand=True, fill="both")
    lab = Label(fm, text="Register as 👤",
                fg='#1c031c', bg=APP_BG,
                font=('Fira Sans', 20), pady=20, padx=20)
    lab.pack(side='top', pady=20)

    for i in range(len(options)):
        radio_button = Radiobutton(fm, text=options[i],
                        variable = x, value = options[i],
                        padx = 10 , pady = 15,font =("Arial", 15), fg ="#a83256",
                        indicatoron=False, width = 50,
                        activebackground='#45193d', activeforeground='white',
                        relief='sunken', bd=5, cursor="hand2",
                        command = order_reg )
        radio_button.pack()

def sign_action():
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill="both")
    lab = Label(fm, text="Sign in as 👤",
                fg='#1c031c', bg=APP_BG,
                font=('Fira Sans', 20), pady=20, padx=20)
    lab.pack(side='top', pady=20)

    for i in range(len(options)):
        radio_button = Radiobutton(fm, text=options[i],
                                   variable=y, value=options[i],
                                   padx=10, pady=15, font=("Arial", 15), fg="#a83256",
                                   indicatoron=False, width=50,
                                   activebackground='#45193d', activeforeground='white',
                                   relief='sunken', bd=5, cursor="hand2",
                                   command=order_sign)
        radio_button.pack()

register = Button(intro_frame, text="📝 Register",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb',
                  activeforeground='white',
                  relief="flat", width=15, height=2, cursor="hand2",
                  command=reg_action)
register.grid(row=2, column=0, padx=2, pady=5)


sign_in = Button(intro_frame, text="🔑 Sign in",
                fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                activebackground='#f0d3eb',
                activeforeground='white',
                relief="flat", width=15, height=2, cursor="hand2",
                command=sign_action)
sign_in.grid(row=2, column=1, padx=2, pady=5)
#-----------------------------------------------------


window.mainloop()