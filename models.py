
from tkinter import *
from tkinter import messagebox

APP_BG = "#fcf7fc"
APP_ICON = "images/logo_.png"
APP_SIZE = "700x500"
APP_TITLE = "Course Management System"
courses = []
students = []
instructors = []
managers = []
mentors = []

def apply_default_arguments(win):
    win.title(APP_TITLE)
    win.config(background=APP_BG)
    win.geometry(APP_SIZE)
    width = win.winfo_screenwidth()
    height = win.winfo_screenheight()
    win.geometry(f"{width}x{height}+0+0")
# ----------------   Classes Part --------------
class User:
    def __init__(self , username , password , email ,phone ,age ):
        self.userName = username
        self.userPassword = password
        self.userPhone = phone
        self.userEmail = email
        self.userAge = age


    def Login(self, name , password):
        if self.userName == name and self.userPassword == password:
            return f"Hello, {self.userName}!"
        else:
            return "invalid username or password"

    def display_info(self):
        return (
            f"Name: {self.userName}\n"
            f"Phone: {self.userPhone}\n"
            f"Age: {self.userAge}\n"
            f"Email: {self.userEmail}"
        )

class Student(User):
    _std_id = 1
    def __init__(self,username , password , email ,phone ,age , collage ):
        super().__init__(username , password , email , phone , age )
        self.enrolled_courses = []
        self.assigment_courses = []
        self.College = collage
        self.id = Student._std_id
        Student._std_id += 1

    def Register_course(self, course):
        self.enrolled_courses.append(course)

    def display_info(self):
        sub_class = super().display_info()
        return sub_class + f"\nCollege: {self.College}"


    def submit_assigment(self , assigment):
        self.assigment_courses.append(assigment)

class Instructor(User):
    _inst_id = 1
    def __init__(self,username , password , email ,phone ,age, speciality ):
        super().__init__(username, password , email, phone , age )
        self.speciality = speciality
        self.taught_courses = []
        self.hours = 0
        self.id = Instructor._inst_id
        Instructor._inst_id += 1


    def display_info(self):

        base = super().display_info()
        return base + f"speciality: {self.speciality}"

    def start_course(self , course , hour ):
        self.hours += hour
        self.taught_courses.append(course)

    def calculate_salary(self):
        return 1000 + self.hours * 150

class Mentor(User):
    _ment_id = 1
    def __init__(self,username , password , email ,phone ,age , speciality):
        super().__init__(username , password , email ,phone ,age )
        self.speciality = speciality
        self.mentor_std_id = []
        self.id = Mentor._ment_id
        Mentor._ment_id += 1


    def display_info(self):
        base = super().display_info()
        return base + f"speciality: {self.speciality}"

    def follow_up(self , st_id ):
        self.mentor_std_id.append(st_id)

    def calculate_salary(self):
        return 5000 + len(self.mentor_std_id) * 10

class Manager(User):
    _manager_id = 1
    def __init__(self,username , password , email ,phone ,age , exp_years , branch ):
        super().__init__(username , password , email ,phone ,age )
        self.exp_years = exp_years
        self.branch = branch
        self.id = Manager._manager_id
        Manager._manager_id += 1


    def display_info(self):

        base = super().display_info()
        return base + f"exp_years: {self.exp_years}\nbranch: {self.branch}"

class Course:
    cd_id = 1
    def __init__(self , Title , Description ,Hours , Price ):
        self.id = Course.cd_id
        self.Title = Title
        self.Description = Description
        self.Hours = Hours
        self.Price = Price
        Course.cd_id += 1

    def display_info(self):
        return {
            "id": self.id,
            "title": self.Title ,
            "description": self.Description,
            "hours": self.Hours,
            "price": self.Price
        }








def add_course(win):
    new_window = Toplevel(win)
    apply_default_arguments(new_window)

    fm = Frame(new_window, bg =APP_BG)
    fm.grid(row=0, column=0)
    lis = ["Title", "Description", "Hours", "Price"]
    entries = {}
    def submit():
        new_course = Course(
            entries["Title"].get(),
            entries["Description"].get(),
            entries["Hours"].get(),
            entries["Price"].get(),
        )
        courses.append(new_course)

        messagebox.showinfo("Success!", "Course added successfully ✅")
        for i in entries:
            entries[i].delete(0, END)

    for i, j in enumerate(lis):
        Label(fm, text=j + ":", font=('Arial', 14), bg=APP_BG).grid(row=i, column=0, sticky="w", padx=5, pady=5)

        ent = Entry(fm, font=('Arial', 14))
        ent.grid(row=i, column=1, padx=5, pady=5)
        entries[j] = ent

    Button(fm, text="Submit", font=('Arial', 14, "bold"),
           bg="#7b2cbf", fg="white", command=submit).grid(row=len(lis), column=1, pady=10)



def view_info(win, obj):
    new_window = Toplevel(win)
    apply_default_arguments(new_window)

    container = Frame(new_window, bg=APP_BG)
    container.pack(expand=True, fill=BOTH, padx=40, pady=40)

    card = Frame(container, bg="white", bd=2, relief="groove")
    card.pack(padx=20, pady=20, fill=BOTH, expand=True)


    Label(card, text="👤 User Info", font=('Arial', 16, 'bold'),
          bg="white", fg="#36142a").grid(row=0, column=0, columnspan=2, pady=(10, 20))

    info = obj.display_info().split("\n")

    for i, line in enumerate(info, start=1):
        if ":" in line:
            key, value = line.split(":", 1)
        else:
            key, value = line, ""

        Label(card, text=key.strip() + ":",
              font=('Arial', 13, 'bold'), bg="white", fg="#36142a", anchor="w").grid(row=i, column=0, sticky="w", padx=15, pady=5)

        Label(card, text=value.strip(),
              font=('Arial', 13), bg="white", fg="#36142a", anchor="w").grid(row=i, column=1, sticky="w", padx=15, pady=5)














