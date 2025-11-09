from tkinter import *
from tkinter import messagebox
from models import *

#-------------------- Functions --------


# -------- registers Functions ------------
def reg_as_student(win):
    fields = ["Username", "Password", "E-mail", "Phone", "Age", "College"]
    entries = {}

    def submit():
        st = Student(
            entries["Username"].get(),
            entries["Password"].get(),
            entries["E-mail"].get(),
            entries["Phone"].get(),
            entries["Age"].get(),
            entries["College"].get()
        )
        students.append(st)
        messagebox.showinfo("Success ✅", f"Student {st.userName} registered successfully!")
        for field in entries:
            entries[field].delete(0, END)
        st_operation(win,st )

    for i, field in enumerate(fields):
        Label(win, text=field + ":", font=('Arial', 14), bg=APP_BG).grid(row=i, column=0, sticky="w", padx=5, pady=5)
        if field == "Password":
            ent = Entry(win, font=('Arial', 14), show="*")
        else:
            ent = Entry(win, font=('Arial', 14))
        ent.grid(row=i, column=1, padx=5, pady=5)
        entries[field] = ent

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=len(fields), column=1, pady=10)



def reg_as_instructor(win):
    fields = ["Username", "Password", "E-mail", "Phone", "Age", "Speciality"]
    entries = {}

    def submit():
        inst = Instructor(
            entries["Username"].get(),
            entries["Password"].get(),
            entries["E-mail"].get(),
            entries["Phone"].get(),
            entries["Age"].get(),
            entries["Speciality"].get()
        )
        instructors.append(inst)
        messagebox.showinfo("Success ✅", f"Instructor {inst.userName} registered successfully!")
        for field in entries:
            entries[field].delete(0, END)
        inst_operation(win, inst )

    for i, field in enumerate(fields):
        Label(win, text=field + ":", font=('Arial', 14), bg=APP_BG).grid(row=i, column=0, sticky="w", padx=5, pady=5)
        if field == "Password":
            ent = Entry(win, font=('Arial', 14), show="*")
        else:
            ent = Entry(win, font=('Arial', 14))
        ent.grid(row=i, column=1, padx=5, pady=5)
        entries[field] = ent

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=len(fields), column=1, pady=10)



def reg_as_mentor(win):
    fields = ["Username", "Password", "E-mail", "Phone", "Age", "Speciality"]
    entries = {}

    def submit():
        ment = Mentor(
            entries["Username"].get(),
            entries["Password"].get(),
            entries["E-mail"].get(),
            entries["Phone"].get(),
            entries["Age"].get(),
            entries["Speciality"].get()
        )
        mentors.append(ment)
        messagebox.showinfo("Success ✅", f"Mentor {ment.userName} registered successfully!")
        for field in entries:
            entries[field].delete(0, END)
        ment_operation(win ,ment)

    for i, field in enumerate(fields):
        Label(win, text=field + ":", font=('Arial', 14), bg=APP_BG).grid(row=i, column=0, sticky="w", padx=5, pady=5)
        if field == "Password":
            ent = Entry(win, font=('Arial', 14), show="*")
        else:
            ent = Entry(win, font=('Arial', 14))
        ent.grid(row=i, column=1, padx=5, pady=5)
        entries[field] = ent

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=len(fields), column=1, pady=10)


def reg_as_manager(win):
    fields = ["Username", "Password", "E-mail", "Phone", "Age", "Exp_Year", "Branch"]
    entries = {}

    def submit():
        manager = Manager(
            entries["Username"].get(),
            entries["Password"].get(),
            entries["E-mail"].get(),
            entries["Phone"].get(),
            entries["Age"].get(),
            entries["Exp_Year"].get(),
            entries["Branch"].get()
        )
        managers.append(manager)
        messagebox.showinfo("Success ✅", f"Manager {manager.userName} registered successfully!")
        for field in entries:
            entries[field].delete(0, END)
        mg_operation(win, manager)

    for i, field in enumerate(fields):
        Label(win, text=field + ":", font=('Arial', 14), bg=APP_BG).grid(row=i, column=0, sticky="w", padx=5, pady=5)
        if field == "Password":
            ent = Entry(win, font=('Arial', 14), show="*")
        else:
            ent = Entry(win, font=('Arial', 14))
        ent.grid(row=i, column=1, padx=5, pady=5)
        entries[field] = ent

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=len(fields), column=1, pady=10)


# ----------  Sign in Functions ----------------


def sign_as_student(win):
    Label(win, text="Username:", font=('Arial', 14), bg=APP_BG).grid(row=0, column=0, padx=5, pady=5)
    username_entry = Entry(win, font=('Arial', 14))
    username_entry.grid(row=0, column=1, padx=5, pady=5)

    Label(win, text="Password:", font=('Arial', 14), bg=APP_BG).grid(row=1, column=0, padx=5, pady=5)
    pass_entry = Entry(win, font=('Arial', 14), show="*")
    pass_entry.grid(row=1, column=1, padx=5, pady=5)

    def submit():
        username = username_entry.get()
        password = pass_entry.get()

        for st in students:
            if st.userName == username and st.userPassword == password:
                messagebox.showinfo("Welcome 🎉", f"Hello {st.userName}!")
                st_operation(win,st )
                return
        messagebox.showerror("Error ❌", "Invalid username or password")

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=3, column=1, pady=10)

def sign_as_manager(win):
    Label(win, text="Username:", font=('Arial', 14), bg=APP_BG).grid(row=0, column=0, padx=5, pady=5)
    username_entry = Entry(win, font=('Arial', 14))
    username_entry.grid(row=0, column=1, padx=5, pady=5)

    Label(win, text="Password:", font=('Arial', 14), bg=APP_BG).grid(row=1, column=0, padx=5, pady=5)
    pass_entry = Entry(win, font=('Arial', 14), show="*")
    pass_entry.grid(row=1, column=1, padx=5, pady=5)

    def submit():
        username = username_entry.get()
        password = pass_entry.get()

        for mg in managers:
            if mg.userName == username and mg.userPassword == password:
                messagebox.showinfo("Welcome 🎉", f"Hello {mg.userName}!")
                mg_operation(win,mg )
                return
        messagebox.showerror("Error ❌", "Invalid username or password")

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=3, column=1, pady=10)


def sign_as_instructor(win):
    Label(win, text="Username:", font=('Arial', 14), bg=APP_BG).grid(row=0, column=0, padx=5, pady=5)
    username_entry = Entry(win, font=('Arial', 14))
    username_entry.grid(row=0, column=1, padx=5, pady=5)

    Label(win, text="Password:", font=('Arial', 14), bg=APP_BG).grid(row=1, column=0, padx=5, pady=5)
    pass_entry = Entry(win, font=('Arial', 14), show="*")
    pass_entry.grid(row=1, column=1, padx=5, pady=5)

    def submit():
        username = username_entry.get()
        password = pass_entry.get()

        for inst in instructors:
            if inst.userName == username and inst.userPassword == password:
                messagebox.showinfo("Welcome 🎉", f"Hello {inst.userName}!")
                inst_operation(win, inst)
                return
        messagebox.showerror("Error ❌", "Invalid username or password")

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=3, column=1, pady=10)


def sign_as_mentor(win):
    Label(win, text="Username:", font=('Arial', 14), bg=APP_BG).grid(row=0, column=0, padx=5, pady=5)
    username_entry = Entry(win, font=('Arial', 14))
    username_entry.grid(row=0, column=1, padx=5, pady=5)

    Label(win, text="Password:", font=('Arial', 14), bg=APP_BG).grid(row=1, column=0, padx=5, pady=5)
    pass_entry = Entry(win, font=('Arial', 14), show="*")
    pass_entry.grid(row=1, column=1, padx=5, pady=5)

    def submit():
        username = username_entry.get()
        password = pass_entry.get()

        for mt in mentors:
            if mt.userName == username and mt.userPassword == password:
                messagebox.showinfo("Welcome 🎉", f"Hello {mt.userName}!")
                ment_operation(win , mt )
                return
        messagebox.showerror("Error ❌", "Invalid username or password")

    Button(win, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=3, column=1, pady=10)

#--------- student operations --------
def st_operation(window,st):
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill='both')

    img = PhotoImage(file='studying_.png')
    lab = Label(fm, image=img, bg=APP_BG)
    lab.image = img
    lab.grid(row=0, column=0, columnspan=2, pady=10)


    but1 = Button(fm, text="ℹ️ View info",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2",
                  command=lambda :view_info(fm , st))

    but2 = Button(fm, text="📚 View enrolled courses",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2")

    but3 = Button(fm, text="💡 Enroll in Course",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=25, height=2, cursor="hand2")


    but1.grid(row=1, column=0, padx=10, pady=10)
    but2.grid(row=1, column=1, padx=10, pady=10)

    fm.grid_columnconfigure(0, weight=1)
    fm.grid_columnconfigure(1, weight=1)

    but3.grid(row=2, column=0, columnspan=2, pady=20)

def mg_operation(window, mg ):
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill='both')

    img = PhotoImage(file='manager_.png')
    lab = Label(fm, image=img, bg=APP_BG)
    lab.image = img
    lab.grid(row=0, column=0, columnspan=2, pady=10)


    but1 = Button(fm, text="ℹ️ View info",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2",
                  command=lambda : view_info(new_window , mg ))

    but2 = Button(fm, text="🛢️ Manage DataBase",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2")

    but3 = Button(fm, text="💡 Start Course",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=25, height=2, cursor="hand2",
                  command=lambda: add_course(new_window))


    but1.grid(row=1, column=0, padx=10, pady=10)
    but2.grid(row=1, column=1, padx=10, pady=10)

    fm.grid_columnconfigure(0, weight=1)
    fm.grid_columnconfigure(1, weight=1)

    but3.grid(row=2, column=0, columnspan=2, pady=20)

def inst_operation(window, inst):
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill='both')

    img = PhotoImage(file='teacher.png')
    lab = Label(fm, image=img, bg=APP_BG)
    lab.image = img
    lab.grid(row=0, column=0, columnspan=2, pady=10)


    but1 = Button(fm, text="ℹ️ View info",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2",
                  command = lambda : view_info(new_window , inst))

    but2 = Button(fm, text="🛢️ Manage Students",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2")

    but3 = Button(fm, text="💡Host Session",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=25, height=2, cursor="hand2")


    but1.grid(row=1, column=0, padx=10, pady=10)
    but2.grid(row=1, column=1, padx=10, pady=10)

    fm.grid_columnconfigure(0, weight=1)
    fm.grid_columnconfigure(1, weight=1)

    but3.grid(row=2, column=0, columnspan=2, pady=20)

def ment_operation(window , ment):
    new_window = Toplevel(window)
    apply_default_arguments(new_window)
    fm = Frame(new_window, bg=APP_BG)
    fm.pack(expand=True, fill='both')

    img = PhotoImage(file='mentor.png')
    lab = Label(fm, image=img, bg=APP_BG)
    lab.image = img
    lab.grid(row=0, column=0, columnspan=2, pady=10)


    but1 = Button(fm, text="ℹ️ View info",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=20, height=2, cursor="hand2",
                  command = lambda : view_info(new_window , ment))

    but2 = Button(fm, text="📖 Submit Assignment | Correct Assignment",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=35, height=2, cursor="hand2")

    but3 = Button(fm, text="📄 Follow-up Students",
                  fg='white', bg='#de9ed3', font=('Arial', 12, 'bold'),
                  activebackground='#f0d3eb', activeforeground='white',
                  relief="flat", width=25, height=2, cursor="hand2")


    but1.grid(row=1, column=0, padx=10, pady=10)
    but2.grid(row=1, column=1, padx=10, pady=10)

    fm.grid_columnconfigure(0, weight=1)
    fm.grid_columnconfigure(1, weight=1)

    but3.grid(row=2, column=0, columnspan=2, pady=20)