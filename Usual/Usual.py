import sqlite3
from tkinter import messagebox
from tkinter import *

def createconnection() :
    global conn,cursor
    conn = sqlite3.connect('Database/Usual_Database.db')
    cursor = conn.cursor()
    return conn,cursor

def mainwindow() :
    root = Tk()
    root.geometry('1780x720')
    root.config(bg='#EE964B')
    root.title("Usual")
    root.option_add('*font',"Garamond 24 bold")
    root.rowconfigure((0,1,2,3),weight=1)
    root.columnconfigure((0,1,2,3),weight=1)
    return root

def LoginPage() :
    global UsernameEntry , PasswordEntry , UsernameInfo , PasswordInfo , LoginFrame
    UsernameInfo = StringVar()
    PasswordInfo = StringVar()
    LoginFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    LoginFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    LoginFrame.columnconfigure((0,1,2,3),weight=1)
    
    Label(LoginFrame,text="Usual",bg='#EE964B',fg='black',font="Garamond 30 bold").grid(row=0,column=0)
    Label(LoginFrame,text="Welcome",bg='#EE964B',fg='black',font="Garamond 36 bold").grid(row=1,columnspan=4)
    Label(LoginFrame,text="Username :",bg='#EE964B').grid(row=2,column=1,sticky='e')
    UsernameEntry = Entry(LoginFrame,bg='#e4fbff',width=20,textvariable = UsernameInfo)
    UsernameEntry.grid(row=2,column=2,padx=20,sticky='w')
    Label(LoginFrame,text="Password :",bg='#EE964B').grid(row=3,column=1,sticky='e')
    PasswordEntry = Entry(LoginFrame,bg='#e4fbff',width=20,show='*',textvariable = PasswordInfo)
    PasswordEntry.grid(row=3,column=2,padx=20,sticky='w')
    Button(LoginFrame,text="Login",bg = "#F4D35E",width=20,command=lambda:Login(UsernameInfo.get(),PasswordInfo.get())).grid(row=4,column=0,columnspan=4)
    Button(LoginFrame,text="Register",bg = "#f4d35e",width=20,command=lambda:Register()).grid(row=5,column=0,columnspan=4)
    LoginFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')

def Retrivedata() :
    global Result
    sql = "SELECT * FROM UserData"
    cursor.execute(sql)
    Result = cursor.fetchall()

def ChangePage(*argv):
    for arg in argv:
        if arg is not None and arg.winfo_exists() :
            arg.place(width=0, height=0)
    try :
        if RegisFrame in argv:
            UsernameInfo.set('')
            PasswordInfo.set('')
            UsernameEntry.focus_force()
    except NameError:
        RegisFrame = None
    try :
        if AdminPageFrame in argv:
            LoginPage()
    except NameError:
        pass
    try :
        if len(argv) == 1 and CartPageFrame in argv:
            CartPageFrame.destroy()
            CanvasFrame.destroy()
    except NameError:
        pass
    try :
        if all(frame in argv for frame in (SuccessfulFrame, PaymentFrame, CheckoutFrame, CanvasFrame, CartPageFrame)):
            if SuccessfulFrame is not None and SuccessfulFrame.winfo_exists():
                SuccessfulFrame.destroy()
            elif CheckoutFrame and CheckoutFrame.winfo_exists():
                CheckoutFrame.destroy()
            elif CartPageFrame and CartPageFrame.winfo_exists():
                CartPageFrame.destroy()
            elif CanvasFrame and CanvasFrame.winfo_exists():
                CanvasFrame.destroy()
            try:
                if PaymentFrame is not None and PaymentFrame.winfo_exists():
                    PaymentFrame.destroy()
            except NameError:
                pass
    except NameError:
        pass
    try :
        if len(argv) == 1 and PaymentFrame in argv:
            try :
                PaymentFrame.destroy()
                CheckoutFrame.destroy()
                Checkout()
            except NameError:
                pass
    except NameError:
        pass
    try :
        if CartPageFrame in argv :
            Quantity_Vars.clear()
            Total_Labels.clear()
    except NameError :
        pass
    if len(argv) == 1 and SelectOrderPage in argv:
        try :
            SelectOrderPage.destroy()
            OrderPageFrame.destroy()
            CheckOrder()
        except NameError :
            pass    
    else:
        if arg is not None and arg.winfo_exists():
            arg.place(width=0,height=0)

def Register() :
    global NewEmail , NewUsername , NewPassword , ConfirmNewPassword , AddressEntry , FirstNameEntry , LastNameEntry , RegisFrame
    root.title("Welcome to User Registration : ")
    root.config(bg='#EE964B')
    RegisFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    RegisFrame.rowconfigure((0,1,2,3,4,5,6,7),weight=1)
    RegisFrame.columnconfigure((0,1),weight=1)
    Label(RegisFrame,text="Usual",bg='#EE964B',fg='black',font="Garamond 30 bold").grid(row=0,column=0)
    Label(RegisFrame,text="Register",font="Garamond 36 bold",fg='black',bg='#EE964B').grid(row=1,column=0,columnspan=2,sticky='news')
    Label(RegisFrame,text='Email : ',bg='#EE964B',fg='black').grid(row=2,column=0,sticky='e',padx=10,pady=5)
    NewEmail = Entry(RegisFrame,width=20,bg='#d3e0ea')
    NewEmail.grid(row=2,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text='Username : ',bg='#EE964B',fg='black').grid(row=3,column=0,sticky='e',padx=10,pady=5)
    NewUsername = Entry(RegisFrame,width=20,bg='#d3e0ea')
    NewUsername.grid(row=3,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text="Password : ",bg='#EE964B',fg='black').grid(row=4,column=0,sticky='e',padx=10,pady=5)
    NewPassword = Entry(RegisFrame,width=20,bg='#d3e0ea',show='*')
    NewPassword.grid(row=4,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text="Confirm Password : ",bg='#EE964B',fg='black').grid(row=5,column=0,sticky='e',padx=10,pady=5)
    ConfirmNewPassword = Entry(RegisFrame,width=20,bg='#d3e0ea',show='*')
    ConfirmNewPassword.grid(row=5,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text="Firstname : ",bg='#EE964B',fg='black').grid(row=6,column=0,sticky='e',padx=10,pady=5)
    FirstNameEntry = Entry(RegisFrame,width=20,bg='#d3e0ea')
    FirstNameEntry.grid(row=6,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text="LastName : ",bg='#EE964B',fg='black').grid(row=7,column=0,sticky='e',padx=10,pady=5)
    LastNameEntry = Entry(RegisFrame,width=20,bg='#d3e0ea')
    LastNameEntry.grid(row=7,column=1,sticky='w',padx=10,pady=5)
    Label(RegisFrame,text="Address : ",bg='#EE964B',fg='black').grid(row=8,column=0,sticky='e',padx=10,pady=0)
    AddressEntry = Entry(RegisFrame,width=20,bg='#d3e0ea')
    AddressEntry.grid(row=8,column=1,columnspan=2,rowspan=2,sticky='w',padx=10,pady=5,ipady=30)
    Button(RegisFrame,text="Cancel",width=10,bg="#F4D35E",command=lambda:ChangePage(RegisFrame)).grid(row=11,column=0,pady=20,ipady=15,padx=20)
    Button(RegisFrame,text="Registration",width=20,bg='#F4D35E',fg='black',command=Registration).grid(row=11,column=1,pady=20,ipady=15,padx=20)
    RegisFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')

def Registration() :
    if NewEmail.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Email")
        NewEmail.focus_force()
    elif NewUsername.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Username")
        NewUsername.focus_force()
    elif NewPassword.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Password")
        NewPassword.focus_force()
    elif ConfirmNewPassword.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Confirm Password")
        ConfirmNewPassword.focus_force()
    elif FirstNameEntry.get() == "" :
        messagebox.showwarning("Admin: ","Please enter First Name")
        FirstNameEntry.focus_force()
    elif LastNameEntry.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Last Name")
        LastNameEntry.focus_force()
    elif AddressEntry.get() == "" :
        messagebox.showwarning("Admin: ","Please enter Address")
        AddressEntry.focus_force()
    else :
        sql = "select * from UserData where Username = ? or Email = ?"
        cursor.execute(sql, [NewUsername.get(), NewEmail.get()])
        Result = cursor.fetchone()
        if Result is not None:
            if Result[4] == NewEmail.get():
                messagebox.showwarning("Admin:", "This Email have already existed\nPlease try again.")
                NewUsername.focus_force()
            elif Result[0] == NewUsername.get():
                messagebox.showwarning("Admin:", "This Username have already existed\nPlease try again.")
                NewEmail.focus_force()
        else:
            if NewPassword.get() == ConfirmNewPassword.get():
                sql = "insert into UserData(Username,Password,FirstName,LastName,Email,Address) values(?,?,?,?,?,?)"
                cursor.execute(sql, [NewUsername.get(), NewPassword.get(), FirstNameEntry.get(), LastNameEntry.get(), NewEmail.get(), AddressEntry.get()])
                conn.commit()
                Retrivedata()
                messagebox.showinfo("Admin:", "Registration Successfully")
                ChangePage(RegisFrame)
            else:
                messagebox.showwarning("Admin:", "Incorrect a confirm password\n Try again")

def Login(User,Pass):
    global Result
    Admin = ''
    if User == "" :
        messagebox.showwarning("Admin:","Please enter username")
        UsernameEntry.focus_force()
    else :
        sql = "select * from UserData where Username = ?"
        cursor.execute(sql,[User])
        Result = cursor.fetchall()
        if Result :
            if Pass == "" :
                messagebox.showwarning("Admin:","Please enter password")
                PasswordEntry.focus_force()
            else :
                sql = "select * from UserData where Username = ? and Password = ? "
                cursor.execute(sql,[User,Pass])
                Result = cursor.fetchone()
                if Result :
                    if Result[6] == "True" :
                        Admin = 'True'
                    else:
                        Admin = 'False'
                    if Admin == 'True' :
                        messagebox.showinfo("Admin:","Login Admin Successfully")
                        LoginFrame.place_forget()
                        MainPageAdmin(Result)
                    else :
                        messagebox.showinfo("Admin:","Login Successfully")
                        LoginFrame.place_forget()
                        MainPage(Result)
                else :
                    messagebox.showwarning("Admin:","Username or Password is Invaild")
        else :
            messagebox.showwarning("Admin:","Username or Password is Invaild")
            UsernameEntry.select_range(0,END)
            UsernameEntry.focus_force()
            
def Display_Products(Start , END):
    global Product , Check
    sql = "SELECT * FROM ItemData LIMIT ?, ?"
    cursor.execute(sql,(Start , END))
    Result = cursor.fetchall()
    Check = len(Result)
    row_num = 4
    col_num = 0
    for i, Product in enumerate(Result):
        if i % 4 == 0 and i != 0:
            row_num += 1
            col_num = 0
            if row_num > 5 :
                row_num = 5
        Button(MainPageFrame, text=Product[1]+'\n'+str(Product[5]), bg='#F4D35E', fg='black',command=lambda P=Product: Cart(P)).grid(row=row_num, column=col_num, sticky='news')
        col_num += 1

def Cart(Product) :
    global CartList
    if Product in CartList :
        messagebox.showwarning("Admin:","This product already in the cart.")
    else :
        messagebox.showinfo("Admin:", "Added to Cart")
        CartList.append(Product)
        
def Show_Next_Products():
    global Start , END
    if Check < END :
        messagebox.showwarning('Admin','This is last page')
    else :
        Start += 8
        END += 8
        Display_Products(Start, END)
    
def Show_Prev_Products():
    global Start, END
    Start -= 8
    END -= 8
    if Start < 0:
        Start = 0
        END = 8
        messagebox.showwarning('Admin','This is first page')
    Display_Products(Start, END)

def MainPage(Result) :
    global MainPageFrame
    MainPageFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    MainPageFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    MainPageFrame.columnconfigure((0,1,2,3),weight=1)
    
    Label(MainPageFrame,text="Usual",bg='#EE964B',fg='black',font="Garamond 24 bold").grid(row=0,column=0)
    Button(MainPageFrame,image=SC_PIC,command=lambda:CartScreen()).grid(row=0,column=3,padx=(0, 100))
    Button(MainPageFrame,image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0,column=3)
    Label(MainPageFrame,text="Category",bg='#EE964B',fg='black').grid(row=1,columnspan=4)
    
    Button(MainPageFrame,image=Food_PIC,bg='#F4D35E',command=lambda:MainPage_Food(Result)).grid(row=2,column=0,sticky='news')
    Button(MainPageFrame,image=Drink_PIC,bg='#F4D35E',command=lambda:MainPage_Drink(Result)).grid(row=2,column=1,sticky='news')
    Button(MainPageFrame,image=Med_PIC,bg='#F4D35E',command=lambda:MainPage_Med(Result)).grid(row=2,column=2,sticky='news')
    Button(MainPageFrame,image=Snack_PIC,bg='#F4D35E',command=lambda:MainPage_Snack(Result)).grid(row=2,column=3,sticky='news')
    
    Label(MainPageFrame,text='Food',bg='#EE964B').grid(row=3,column=0)
    Label(MainPageFrame,text='Drink',bg='#EE964B').grid(row=3,column=1)
    Label(MainPageFrame,text='Med',bg='#EE964B').grid(row=3,column=2)
    Label(MainPageFrame,text='Snack',bg='#EE964B').grid(row=3,column=3)
    
    Display_Products(Start, 8)
    
    prev_button = Button(MainPageFrame, text="Previous", command=lambda:Show_Prev_Products(),width=10)
    prev_button.grid(row=6, column=0, sticky='sw',ipady=10)
    next_button = Button(MainPageFrame, text="Next", command=lambda:Show_Next_Products(),width=10)
    next_button.grid(row=6, column=3, sticky='se',ipady=10)
    
    MainPageFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
def MainPage_Food(Result) :
    global MainPageFoodFrame , Start , END, MainItemPage
    Start = 0
    END = 0
    MainPageFoodFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    MainPageFoodFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    MainPageFoodFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(MainPageFoodFrame,text="Back To MainMenu",bg='#F4D35E',fg='black',command=lambda:ChangePage(MainPageFoodFrame)).grid(row=0,column=0,sticky='nw')
    Button(MainPageFoodFrame,image=SC_PIC,command=lambda:CartScreen()).grid(row=0,column=3,padx=(0, 100))
    Button(MainPageFoodFrame,image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0,column=3)
    Label(MainPageFoodFrame,text="Category",bg='#EE964B',fg='black',font="Garamond 32 bold").grid(row=1,columnspan=4)
    Label(MainPageFoodFrame, text='Food', compound='right', image=Food_PIC, bg='#EE964B', padx=100,font="Garamond 72 bold").grid(row=2,rowspan=2, column=0, columnspan=4, sticky='news')
    
    MainItemPage = Frame(MainPageFoodFrame)
    MainItemPage.rowconfigure((0,1,2,3), weight=0)
    MainItemPage.rowconfigure((4,5), weight=50)
    MainItemPage.columnconfigure((0,1,2,3), weight=25)
    MainItemPage.grid(row=4,column=0,columnspan=4,sticky="news")

    Display_Products_Food(Start , 8)
    
    prev_button = Button(MainPageFoodFrame, text="Previous", bg='#F4D35E', command=lambda:Show_Prev_Products_Food(),width=10)
    prev_button.grid(row=6, column=0, sticky='sw',ipady=10)
    next_button = Button(MainPageFoodFrame, text="Next", bg='#F4D35E', command=lambda:Show_Next_Products_Food(),width=10)
    next_button.grid(row=6, column=3, sticky='se',ipady=10)
    
    MainPageFoodFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
def Display_Products_Food(Start , END):
    global Product , Check
    sql = "SELECT * FROM ItemData WHERE Category=? LIMIT ?, ?"
    cursor.execute(sql,('Food', Start , END))
    Result = cursor.fetchall()
    Check = len(Result)
    row_num = 4
    col_num = 0
    for i, Product in enumerate(Result):
        if i % 4 == 0 and i != 0:
            row_num += 1
            col_num = 0
            if row_num > 5 :
                row_num = 5
        Button(MainItemPage, text=Product[1]+'\n'+str(Product[5]), bg='#F4D35E', fg='black',command=lambda P=Product: Cart(P)).grid(row=row_num, column=col_num,sticky='news')
        col_num += 1
    
def Show_Next_Products_Food():
    global Start , END
    if Check < END :
        messagebox.showwarning('Admin','This is last page')
    else :
        Start += 8
        END += 8
        Display_Products_Food(Start, END)
        
def Show_Prev_Products_Food():
    global Start, END
    Start -= 8
    END -= 8
    if Start < 0:
        Start = 0
        END = 8
        messagebox.showwarning('Admin','This is first page')
    Display_Products_Food(Start, END)
    
def MainPage_Drink(Result) :
    global MainPageDrinkFrame , Start , END, MainItemPage
    Start = 0
    END = 0
    MainPageDrinkFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    MainPageDrinkFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    MainPageDrinkFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(MainPageDrinkFrame,text="Back To MainMenu",bg='#F4D35E',fg='black',command=lambda:ChangePage(MainPageDrinkFrame)).grid(row=0,column=0,sticky='nw')
    Button(MainPageDrinkFrame,image=SC_PIC,command=lambda:CartScreen()).grid(row=0,column=3,padx=(0, 100))
    Button(MainPageDrinkFrame,image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0,column=3)
    Label(MainPageDrinkFrame,text="Category",bg='#EE964B',fg='black',font="Garamond 32 bold").grid(row=1,columnspan=4)
    Label(MainPageDrinkFrame, text='Drink', compound='right', image=Drink_PIC, bg='#EE964B', padx=100,font="Garamond 72 bold").grid(row=2,rowspan=2, column=0, columnspan=4, sticky='news')
    
    MainItemPage = Frame(MainPageDrinkFrame)
    MainItemPage.rowconfigure((0,1,2,3), weight=0)
    MainItemPage.rowconfigure((4,5), weight=50)
    MainItemPage.columnconfigure((0,1,2,3), weight=25)
    MainItemPage.grid(row=4,column=0,columnspan=4,sticky="news")

    Display_Products_Drink(Start , 8)
    
    prev_button = Button(MainPageDrinkFrame, text="Previous",bg='#F4D35E', command=lambda:Show_Prev_Products_Drink(),width=10)
    prev_button.grid(row=6, column=0, sticky='sw',ipady=10)
    next_button = Button(MainPageDrinkFrame, text="Next",bg='#F4D35E' ,command=lambda:Show_Next_Products_Drink(),width=10)
    next_button.grid(row=6, column=3, sticky='se',ipady=10)
    
    MainPageDrinkFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
def Display_Products_Drink(Start , END):
    global Product , Check
    sql = "SELECT * FROM ItemData WHERE Category=? LIMIT ?, ?"
    cursor.execute(sql,('Drink', Start , END))
    Result = cursor.fetchall()
    Check = len(Result)
    row_num = 4
    col_num = 0
    for i, Product in enumerate(Result):
        if i % 4 == 0 and i != 0:
            row_num += 1
            col_num = 0
            if row_num > 5 :
                row_num = 5
        Button(MainItemPage, text=Product[1]+'\n'+str(Product[5]), bg='#F4D35E', fg='black',command=lambda P=Product: Cart(P)).grid(row=row_num, column=col_num, sticky='news')
        col_num += 1
    
def Show_Next_Products_Drink():
    global Start , END
    if Check < END :
        messagebox.showwarning('Admin','This is last page')
    else :
        Start += 8
        END += 8
        Display_Products_Drink(Start, END)
        
def Show_Prev_Products_Drink():
    global Start, END
    Start -= 8
    END -= 8
    if Start < 0:
        Start = 0
        END = 8
        messagebox.showwarning('Admin','This is first page')
    Display_Products_Drink(Start, END)

def MainPage_Med(Result) :
    global MainPageMedFrame , Start , END, MainItemPage
    Start = 0
    END = 0
    MainPageMedFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    MainPageMedFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    MainPageMedFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(MainPageMedFrame,text="Back To MainMenu",bg='#F4D35E',fg='black',command=lambda:ChangePage(MainPageMedFrame)).grid(row=0,column=0,sticky='nw')
    Button(MainPageMedFrame,image=SC_PIC,command=lambda:CartScreen()).grid(row=0,column=3,padx=(0, 100))
    Button(MainPageMedFrame,image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0,column=3)
    Label(MainPageMedFrame,text="Category",bg='#EE964B',fg='black',font="Garamond 32 bold").grid(row=1,columnspan=4)
    Label(MainPageMedFrame, text='Med', compound='right', image=Med_PIC, bg='#EE964B', padx=100,font="Garamond 72 bold").grid(row=2,rowspan=2, column=0, columnspan=4, sticky='news')
    
    MainItemPage = Frame(MainPageMedFrame)
    MainItemPage.rowconfigure((0,1,2,3), weight=0)
    MainItemPage.rowconfigure((4,5), weight=50)
    MainItemPage.columnconfigure((0,1,2,3), weight=25)
    MainItemPage.grid(row=4,column=0,columnspan=4,sticky="news")

    Display_Products_Med(Start , 8)
    
    prev_button = Button(MainPageMedFrame, text="Previous",bg = "#F4D35E", command=lambda:Show_Prev_Products_Med(),width=10)
    prev_button.grid(row=6, column=0, sticky='sw',ipady=10)
    next_button = Button(MainPageMedFrame, text="Next",bg = "#F4D35E", command=lambda:Show_Next_Products_Med(),width=10)
    next_button.grid(row=6, column=3, sticky='se',ipady=10)
    
    MainPageMedFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
def Display_Products_Med(Start , END):
    global Product , Check
    sql = "SELECT * FROM ItemData WHERE Category=? LIMIT ?, ?"
    cursor.execute(sql,('Med', Start , END))
    Result = cursor.fetchall()
    Check = len(Result)
    row_num = 4
    col_num = 0
    for i, Product in enumerate(Result):
        if i % 4 == 0 and i != 0:
            row_num += 1
            col_num = 0
            if row_num > 5 :
                row_num = 5
        Button(MainItemPage, text=Product[1]+'\n'+str(Product[5]), bg='#F4D35E', fg='black',command=lambda P=Product: Cart(P)).grid(row=row_num, column=col_num, sticky='news')
        col_num += 1
    
def Show_Next_Products_Med():
    global Start , END
    if Check < END :
        messagebox.showwarning('Admin','This is last page')
    else :
        Start += 8
        END += 8
        Display_Products_Med(Start, END)
        
def Show_Prev_Products_Med():
    global Start, END
    Start -= 8
    END -= 8
    if Start < 0:
        Start = 0
        END = 8
        messagebox.showwarning('Admin','This is first page')
    Display_Products_Med(Start, END)

def MainPage_Snack(Result) :
    global MainPageSnackFrame , Start , END, MainItemPage
    Start = 0
    END = 0
    MainPageSnackFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    MainPageSnackFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    MainPageSnackFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(MainPageSnackFrame,text="Back To MainMenu",bg='#F4D35E',fg='black',command=lambda:ChangePage(MainPageSnackFrame)).grid(row=0,column=0,sticky='nw')
    Button(MainPageSnackFrame,image=SC_PIC,command=lambda:CartScreen()).grid(row=0,column=3,padx=(0, 100))
    Button(MainPageSnackFrame,image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0,column=3)
    Label(MainPageSnackFrame,text="Category",bg='#EE964B',fg='black',font="Garamond 32 bold").grid(row=1,columnspan=4)
    Label(MainPageSnackFrame, text='Snack', compound='right', image=Snack_PIC, bg='#EE964B', padx=100,font="Garamond 72 bold").grid(row=2,rowspan=2, column=0, columnspan=4, sticky='news')
    
    MainItemPage = Frame(MainPageSnackFrame)
    MainItemPage.rowconfigure((0,1,2,3), weight=0)
    MainItemPage.rowconfigure((4,5), weight=50)
    MainItemPage.columnconfigure((0,1,2,3), weight=25)
    MainItemPage.grid(row=4,column=0,columnspan=4,sticky="news")
    
    Display_Products_Snack(Start , 8)
    
    prev_button = Button(MainPageSnackFrame, text="Previous", bg='#F4D35E', command=lambda:Show_Prev_Products_Snack(),width=10)
    prev_button.grid(row=6, column=0, sticky='sw',ipady=10)
    next_button = Button(MainPageSnackFrame, text="Next", bg='#F4D35E', command=lambda:Show_Next_Products_Snack(),width=10)
    next_button.grid(row=6, column=3, sticky='se',ipady=10)
    
    MainPageSnackFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
def Display_Products_Snack(Start , END):
    global Product , Check
    sql = "SELECT * FROM ItemData WHERE Category=? LIMIT ?, ?"
    cursor.execute(sql,('Snack', Start , END))
    Result = cursor.fetchall()
    Check = len(Result)
    row_num = 4
    col_num = 0
    for i, Product in enumerate(Result):
        if i % 4 == 0 and i != 0:
            row_num += 1
            col_num = 0
            if row_num > 5 :
                row_num = 5
        Button(MainItemPage, text=Product[1]+'\n'+str(Product[5]), bg='#F4D35E', fg='black',command=lambda P=Product: Cart(P)).grid(row=row_num, column=col_num, sticky='news')
        col_num += 1
    
def Show_Next_Products_Snack():
    global Start , END
    if Check < END :
        messagebox.showwarning('Admin','This is last page')
    else :
        Start += 8
        END += 8
        Display_Products_Snack(Start, END)
        
def Show_Prev_Products_Snack():
    global Start, END
    Start -= 8
    END -= 8
    if Start < 0:
        Start = 0
        END = 8
        messagebox.showwarning('Admin','This is first page')
    Display_Products_Snack(Start, END)
    
def MainPageAdmin(Result) :
    global AdminPageFrame , ProducerProduct , NameProduct , DescriptionProduct , CategoryProduct , Item_ID , StockProduct , PriceProduct
    sql = "SELECT * FROM ItemData"
    cursor.execute(sql)
    Data = cursor.fetchall()
    row_num = 2
    
    AdminPageFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    AdminPageFrame.rowconfigure((0),weight=1)
    AdminPageFrame.rowconfigure((1),weight=1)
    AdminPageFrame.rowconfigure((2),weight=5)
    AdminPageFrame.columnconfigure((0,1,2,3,4,5,6,7,8),weight=1)
    
    Button(AdminPageFrame,text='Logout',bg='#F4D35E',command=lambda:(ChangePage(AdminPageFrame))).grid(row=0,column=0,columnspan=2)
    Label(AdminPageFrame,text='Admin Page',bg='#EE964B',font="Garamond 36 bold").grid(row=0,column=0,columnspan=9)
    Button(AdminPageFrame,text='Check Order',bg='#F4D35E',command=lambda:(ChangePage(AdminPageFrame),CheckOrder())).grid(row=0,column=7,columnspan=2)
    
    Label(AdminPageFrame,text='ID',bg='#EE964B',width=9).grid(row=1,column=0,sticky='news')
    Label(AdminPageFrame,text='Name',bg='#EE964B',width=9).grid(row=1,column=1,sticky='news')
    Label(AdminPageFrame,text='Category',bg='#EE964B',width=9).grid(row=1,column=2,sticky='news')
    Label(AdminPageFrame,text='Producer',bg='#EE964B',width=9).grid(row=1,column=3,sticky='news')
    Label(AdminPageFrame,text='Description',bg='#EE964B',width=25).grid(row=1,column=4,sticky='news')
    Label(AdminPageFrame,text='Price',bg='#EE964B',width=10).grid(row=1,column=5,sticky='news')
    Label(AdminPageFrame,text='Stock',bg='#EE964B',width=9).grid(row=1,column=6,sticky='news')
    
    Button(AdminPageFrame,text='Add Product',bg='#F4D35E',width=22,command=lambda:(ChangePage(AdminPageFrame),AddProductPage())).grid(row=1,column=7,columnspan=2,sticky='news')
    
    scrollbar = Scrollbar(AdminPageFrame)
    AdminCanvas = Canvas(AdminPageFrame, yscrollcommand=scrollbar.set)
    scrollbar.config(command=AdminCanvas.yview)
    AdminCanvas.grid(row=2, column=0, rowspan=row_num, columnspan=13, sticky='news')
    ScrollAdminFrame = Frame(AdminCanvas, bg='#e09970')
    AdminCanvas.create_window((0, 0), window=ScrollAdminFrame, anchor='nw')
    AdminCanvas.bind_all('<MouseWheel>', lambda event: AdminCanvas.yview_scroll(int(-1*(event.delta/120)), 'units'))
    
    for i, Item in enumerate(Data):
        ProducerProduct , NameProduct , DescriptionProduct , CategoryProduct = StringVar() , StringVar() , StringVar() , StringVar()
        Item_ID , StockProduct , PriceProduct = IntVar() , IntVar() , IntVar()
        row_num += 1
        
        Item_ID.set(int(Item[0]))
        NameProduct.set(str(Item[1]))
        CategoryProduct.set(str(Item[2]))
        ProducerProduct.set(str(Item[3]))
        DescriptionProduct.set(str(Item[4]))
        PriceProduct.set(int(Item[5]))
        StockProduct.set(int(Item[6]))
        
        ItemID = Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=Item_ID , width=10)
        ItemID.grid(row=row_num, column=0, sticky='news')
        ItemName = Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=NameProduct , width=10)
        ItemName.grid(row=row_num, column=1, sticky='news')
        ItemCate = Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=CategoryProduct , width=10)
        ItemCate.grid(row=row_num, column=2, sticky='news')
        ItemPro = Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=ProducerProduct , width=10)
        ItemPro.grid(row=row_num, column=3, sticky='news')
        ItemDes= Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=DescriptionProduct , width=30)
        ItemDes.grid(row=row_num, column=4, sticky='news')
        ItemPrice = Entry(ScrollAdminFrame,bg='#EBEBD3', fg='black',textvariable=PriceProduct , width=10)
        ItemPrice.grid(row=row_num, column=5, sticky='news')
        ItemStock = Entry(ScrollAdminFrame, bg='#EBEBD3', fg='black',textvariable=StockProduct , width=10)
        ItemStock.grid(row=row_num, column=6, sticky='news')
        Edit_Button = Button(ScrollAdminFrame, text='Edit', bg='#EBEBD3', fg='black', width=9 ,command=lambda i=i, NP=NameProduct, CP=CategoryProduct, PP=ProducerProduct,DP=DescriptionProduct, PR=PriceProduct, SP=StockProduct , ID=Item_ID:EditItem(i, NP.get(), CP.get(), PP.get(), DP.get(), PR.get(), SP.get(),ID.get()))
        Edit_Button.grid(row=row_num, column=7, sticky='news')
        Delete_Button = Button(ScrollAdminFrame, text='Remove', bg='#EBEBD3', fg='black', width=9 ,command=lambda i=i , ID=Item_ID:DeleteItem(i , ID.get()))
        Delete_Button.grid(row=row_num, column=8, sticky='news')
        
    AdminCanvas.rowconfigure(0, weight=1)
    AdminCanvas.columnconfigure(0, weight=1)
    
    ScrollAdminFrame.rowconfigure(list(range(2, row_num+1)), weight=1)
    ScrollAdminFrame.columnconfigure((0,1,2,3,4,5,6,7,8,9), weight=1)

    ScrollAdminFrame.update_idletasks()
    AdminCanvas.config(scrollregion=AdminCanvas.bbox('all'))
    scrollbar.grid(row=2, column=13, rowspan=row_num, sticky='ns')
    AdminPageFrame.columnconfigure(5, weight=1, minsize=100)
    AdminPageFrame.grid(row=0, column=0, columnspan=4, rowspan=4, sticky='news')
    
    def EditItem(Index , Name , Category , Producer , Description , Price , Stock , ID):
        global cursor, conn
        Confirm = messagebox.askyesno("Confirm Update", "Are you sure you want to update this item?")
        if Confirm:
            sql = "UPDATE ItemData SET Name=?, Category=?, Producer=?, Description=? , Price=? , Stock=? WHERE Item_ID=?"
            cursor.execute(sql, (Name , Category , Producer , Description , Price , Stock , ID))
            messagebox.showinfo("Admin:", "Updated your item successfully")
            conn.commit()
            ChangePage(AdminPageFrame)
            MainPageAdmin(Result)
            
    def DeleteItem(Index , ID):
        global cursor, conn
        Confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?")
        if Confirm:
            sql = "DELETE FROM ItemData WHERE Item_ID=?"
            cursor.execute(sql,(ID,))
            messagebox.showinfo("Admin:", "Delete your item successfully")
            conn.commit()
            ChangePage(AdminPageFrame)
            MainPageAdmin(Result)
        
def AddProductPage() :
    global AddItemFrame , AddName , SelectedCate , AddProducer , AddDescription , AddPrice , AddStock
    SelectedCate = StringVar()
    
    AddItemFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    AddItemFrame.rowconfigure((0,1,2,3,4,5,6,7,8,9,10,11,12),weight=1)
    AddItemFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(AddItemFrame,text="Cancel",width=20,bg='#F4D35E',fg='black',command=lambda:(ChangePage(AddItemFrame),MainPageAdmin(Result))).grid(row=0,column=0)
    Label(AddItemFrame,text="Add Item Section",font="Garamond 36 bold",fg='black',bg='#EE964B').grid(row=1,column=1,columnspan=2,sticky='news')
    Label(AddItemFrame,text='Name : ',bg='#EE964B',fg='black').grid(row=2,column=1,sticky='e',padx=10,pady=5)
    AddName = Entry(AddItemFrame,width=20,bg='#d3e0ea')
    AddName.grid(row=2,column=2,sticky='w',padx=10,pady=5)
    Label(AddItemFrame,text='Category : ',bg='#EE964B',fg='black').grid(row=3,column=1,sticky='e',padx=10,pady=5)
    Category1 = Radiobutton(AddItemFrame,text="Snack",bg='#EE964B',fg='white',value='Snack',variable=SelectedCate,selectcolor='black')
    Category1.grid(row=3,column=2,sticky='w',padx=10,pady=5)
    Category2 = Radiobutton(AddItemFrame,text="Food",bg='#EE964B',fg='white',value='Food',variable=SelectedCate,selectcolor='black')
    Category2.grid(row=4,column=2,sticky='w',padx=10,pady=5)
    Category3 = Radiobutton(AddItemFrame,text="Drink",bg='#EE964B',fg='white',value='Drink',variable=SelectedCate,selectcolor='black')
    Category3.grid(row=5,column=2,sticky='w',padx=10,pady=5)
    Category4 = Radiobutton(AddItemFrame,text="Med",bg='#EE964B',fg='white',value='Med',variable=SelectedCate,selectcolor='black')
    Category4.grid(row=6,column=2,sticky='w',padx=10,pady=5)
    Label(AddItemFrame,text="Producer : ",bg='#EE964B',fg='black').grid(row=7,column=1,sticky='e',padx=10,pady=5)
    AddProducer = Entry(AddItemFrame,width=20,bg='#d3e0ea')
    AddProducer.grid(row=7,column=2,sticky='w',padx=10,pady=5)
    Label(AddItemFrame,text="Description : ",bg='#EE964B',fg='black').grid(row=8,column=1,sticky='e',padx=10,pady=5)
    AddDescription = Entry(AddItemFrame,width=20,bg='#d3e0ea')
    AddDescription.grid(row=8,column=2,sticky='w',padx=10,pady=5)
    Label(AddItemFrame,text="Price : ",bg='#EE964B',fg='black').grid(row=9,column=1,sticky='e',padx=10,pady=5)
    AddPrice = Entry(AddItemFrame,width=20,bg='#d3e0ea')
    AddPrice.grid(row=9,column=2,sticky='w',padx=10,pady=5)
    Label(AddItemFrame,text="Stock : ",bg='#EE964B',fg='black').grid(row=10,column=1,sticky='e',padx=10,pady=5)
    AddStock = Entry(AddItemFrame,width=20,bg='#d3e0ea')
    AddStock.grid(row=10,column=2,sticky='w',padx=10,pady=5)
    Button(AddItemFrame,text="Add Product",width=20,bg='#F4D35E',fg='black',command=lambda:CheckItem()).grid(row=11,column=4,sticky='news')
    
    AddItemFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')
    
def CheckItem() :
    if AddName.get() == "" :
        messagebox.showwarning("Admin: ","Please enter item name")
        AddName.focus_force()
    elif SelectedCate.get() == "" :
        messagebox.showwarning("Admin: ","Please enter item category")
    elif AddProducer.get() == "" :
        messagebox.showwarning("Admin: ","Please enter item producer")
        AddProducer.focus_force()
    elif AddDescription.get() == "" :
        messagebox.showwarning("Admin: ","Please enter item description")
        AddDescription.focus_force()
    elif AddPrice.get() == "" or not AddPrice.get().isdigit() :
        if AddPrice.get() == "":
            messagebox.showwarning("Admin:", "Please enter add price")
            AddPrice.focus_force()
        elif not AddPrice.get().isdigit():
            messagebox.showwarning("Admin:", "Please enter only digit number")
            AddPrice.focus_force()
    elif AddStock.get() == "" or not AddStock.get().isdigit() :
        if AddStock.get() == "":
            messagebox.showwarning("Admin:", "Please enter add stock")
            AddStock.focus_force()
        elif not AddStock.get().isdigit():
            messagebox.showwarning("Admin:", "Please enter only digit number")
            AddStock.focus_force()
    else:
        sql = "INSERT INTO ItemData(Name,Category,Producer,Description,Price,Stock) values(?,?,?,?,?,?)"
        cursor.execute(sql, [AddName.get(), SelectedCate.get(), AddProducer.get(), AddDescription.get(), AddPrice.get(), AddStock.get()])
        conn.commit()
        messagebox.showinfo("Admin:", "Sucessfully Add Item")
        ChangePage(AddItemFrame)
        MainPageAdmin(Result)
        
def CheckOrder() :
    global OrderPageFrame , OrderCanvasFrame , SearchBox
    sql = "SELECT * FROM Coming_Order"
    cursor.execute(sql)
    Order = cursor.fetchall()
    OrderPageFrame = Frame(root, bg='#EE964B', bd=7, relief='ridge')
    OrderPageFrame.rowconfigure((0,1,2), weight=0)
    OrderPageFrame.rowconfigure(3, weight=1)
    OrderPageFrame.columnconfigure((0,1,2,3),weight=1)

    Button(OrderPageFrame, text='Back', bg='#F4D35E', command=lambda:(ChangePage(OrderPageFrame,OrderCanvasFrame),MainPageAdmin(Result)),width=10).grid(row=0, column=0,sticky='w')
    Label(OrderPageFrame,text='Order',font="Garamond 36 bold",bg='#EE964B').grid(row=1, column=0)
    Label(OrderPageFrame,text='Search Order_ID : ',font="Garamond 36 bold",bg='#EE964B').grid(row=1, column=1)
    SearchBox = Entry(OrderPageFrame,width=25)
    SearchBox.grid(row=1,column=2,pady=20)
    SearchButton = Button(OrderPageFrame,image=Search_PIC,command=lambda:SearchOrder(),bg='#EE964B')
    SearchButton.grid(row=1,column=3,pady=20)

    OrderCanvasFrame = Canvas(OrderPageFrame, bg='#EE964B', height=300, width=400)
    scrollbar = Scrollbar(OrderPageFrame, orient='vertical', command=OrderCanvasFrame.yview)
    scrollbar.grid(row=3, column=4, sticky='ns')
    OrderCanvasFrame.grid(row=3, column=0, columnspan=5, sticky='news')
    OrderCanvasFrame.configure(yscrollcommand=scrollbar.set)
    OrderCanvasFrame.bind_all('<MouseWheel>', lambda event: OrderCanvasFrame.yview_scroll(int(-1*(event.delta/120)), 'units'))

    OrderFrame = Frame(OrderCanvasFrame, bg='#EE964B')
    OrderCanvasFrame.create_window((0, 0), window=OrderFrame, anchor='nw')
    
    for Index, ID in enumerate(Order):        
        Button(OrderFrame,text='Order_ID : '+str(ID[0]),command=lambda Index=Index:SelectOrder(Index),width=70).grid(row=Index,column=0,sticky='w')
        Label(OrderFrame,text='Status : '+str(ID[4]),bg='#EE964B').grid(row=Index,column=1,sticky='w')

    OrderFrame.update_idletasks()
    OrderCanvasFrame.config(scrollregion=OrderCanvasFrame.bbox('all'))
    
    OrderPageFrame.grid(row=0, column=0, columnspan=4, rowspan=4, sticky='news')
    
def SearchOrder() :
    sql = "SELECT * FROM COMING_ORDER WHERE Order_ID=? "
    cursor.execute(sql,[SearchBox.get()])
    Found = cursor.fetchone()
    if Found :
        SelectOrder(SearchBox.get())
    else :
        messagebox.showwarning("Admin:","This order not found")
    
def SelectOrder(Index):
    global SelectOrderPage
    sql = "SELECT * FROM COMING_ORDER WHERE Order_ID=? "
    cursor.execute(sql, (Index,))
    Data = cursor.fetchone()
    
    Items = list(map(str.strip, Data[1].split(',')))
    Quantity_Order, ItemName_Order = [], []

    for item in Items:
        item_name, quantity = item.split(' (')
        ItemName_Order.append(item_name)
        Quantity_Order.append(int(quantity[:-1]))

    SelectOrderPage = Frame(root, bg='#EE964B', bd=7, relief='ridge')
    SelectOrderPage.rowconfigure((0,1,2,3,4,5,6,7), weight=1)
    SelectOrderPage.columnconfigure((0,1,2,3), weight=1)

    Button(SelectOrderPage, text='Back', bg='#F4D35E',command=lambda:ChangePage(SelectOrderPage)).grid(row=0, column=0,sticky='nw',ipadx=100)
    Label(SelectOrderPage, text='Detail', font="Garamond 36 bold", bg='#EE964B').grid(row=0,column=0,columnspan=4)
    Label(SelectOrderPage, text='Order ID : ' + str(Index) , bg='#EE964B').grid(row=1, column=0, columnspan=4)

    OrderShowCanvasFrame = Canvas(SelectOrderPage, bg='#EE964B', height=300, width=400,highlightbackground='#000000')
    scrollbar = Scrollbar(SelectOrderPage, orient='vertical', command=OrderShowCanvasFrame.yview)
    scrollbar.grid(row=2, column=4, sticky='ns')
    OrderShowCanvasFrame.grid(row=2, column=0, columnspan=4, sticky='news')
    OrderShowCanvasFrame.configure(yscrollcommand=scrollbar.set)
    OrderShowCanvasFrame.bind_all('<MouseWheel>', lambda event: OrderShowCanvasFrame.yview_scroll(int(-1*(event.delta/120)), 'units'))
    OrderItemListFrame = Frame(OrderShowCanvasFrame, bg='#EE964B')
    OrderShowCanvasFrame.create_window((0, 0), window=OrderItemListFrame, anchor='nw')

    for index in range(len(ItemName_Order)):
        Label(OrderItemListFrame, text='Item Name : ' + str(ItemName_Order[index]),width=50 , bg='#EE964B').grid(row=index, column=0,sticky='e')
        Label(OrderItemListFrame, text=str(Quantity_Order[index]) + 'EA' , bg='#EE964B').grid(row=index, column=1,sticky='w')

    Label(SelectOrderPage, text='Order Method : ' + str(Data[2]), bg='#EE964B').grid(row=3, column=0, columnspan=4)
    Label(SelectOrderPage, text='Total Price : ' + str(Data[3]), bg='#EE964B').grid(row=4, column=0, columnspan=4)
    Label(SelectOrderPage, text='Status : ' + str(Data[4]), bg='#EE964B').grid(row=5, column=0, columnspan=4)
    
    ConfirmButton = Button(SelectOrderPage, text='Complete Order', bg='#F4D35E',command=lambda:Update_Status(Data))
    ConfirmButton.grid(row=6, column=0, columnspan=4,sticky='news')

    OrderShowCanvasFrame.update_idletasks()
    OrderShowCanvasFrame.config(scrollregion=OrderShowCanvasFrame.bbox('all'))

    SelectOrderPage.grid(row=0, column=0, columnspan=4, rowspan=4, sticky='news')
    
def Update_Status(Data) :
    if Data[4] == 'Complete':
        messagebox.showinfo("Admin:", "This order already complete delivered")
    else :
        Confirm = messagebox.askyesno("Admin:", "Are you sure ?")
        if Confirm :
            sql = "UPDATE Coming_Order SET Status=? WHERE Order_ID=?"
            cursor.execute(sql, ('Complete', Data[0],))
            conn.commit()
            messagebox.showinfo("Admin:", "Sucessfully Delivered")
            ChangePage(SelectOrderPage,)
    
def Delete_Product(Index):
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?")
    if confirm:
        del CartList[Index]
        Quantity_Vars.clear()
        Total_Labels.clear()
        CartPageFrame.destroy()
        CartScreen()
        
def CartScreen():
    global CartPageFrame , CanvasFrame , TotalPrice_Label
    CartPageFrame = Frame(root, bg='#F4D35E', bd=7, relief='ridge')
    CartPageFrame.rowconfigure((0,1,2), weight=0)
    CartPageFrame.rowconfigure(3, weight=1)
    CartPageFrame.columnconfigure(0, weight=1)

    Button(CartPageFrame, text='Cancel', bg='#EBEBD3', command=lambda:ChangePage(CartPageFrame,CanvasFrame)).grid(row=0, column=0, sticky='w')
    Button(CartPageFrame, image=SC_PIC).grid(row=0, column=1,padx=(0, 30))
    Button(CartPageFrame, image=Profile_PIC,command=lambda:ProfilePage()).grid(row=0, column=2)

    CanvasFrame = Canvas(CartPageFrame, bg='#EE964B', height=300, width=400)
    scrollbar = Scrollbar(CartPageFrame, orient='vertical', command=CanvasFrame.yview)
    scrollbar.grid(row=3, column=3, sticky='ns')
    CanvasFrame.grid(row=3, column=0, columnspan=3, sticky='news')
    CanvasFrame.configure(yscrollcommand=scrollbar.set)
    CanvasFrame.bind_all('<MouseWheel>', lambda event: CanvasFrame.yview_scroll(int(-1*(event.delta/120)), 'units'))
    ProductsFrame = Frame(CanvasFrame, bg='#EE964B')
    CanvasFrame.create_window((0, 0), window=ProductsFrame, anchor='nw')
    
    Total_Price = sum([Product[5] for Product in CartList])
    Total.set(Total_Price)
        
    for i, Product in enumerate(CartList):
        Quantity_Var = IntVar(value=1)
        Quantity_Vars.append(Quantity_Var)
        
        Label(ProductsFrame,text='สินค้าชื่อ : '+str(Product[1]),bg="#EE964B").grid(row=i, column=1,padx=10,pady=5,sticky='w')
        Label(ProductsFrame,text='ราคา : '+str(Product[5]),bg="#EE964B").grid(row=i,column=2,padx=10,pady=5,sticky='w')
        Amt = Spinbox(ProductsFrame, from_=1,to=Product[6],textvariable=Quantity_Var,command=lambda i=i: UpdateItem(i,Total,TotalPrice_Label))
        Amt.grid(row=i,column=3,padx=10,pady=5,sticky='w')
        Total_Label = Label(ProductsFrame,text='ราคารวมของสินค้า : '+str(Product[5]),bg="#EE964B")
        Total_Label.grid(row=i,column=4,padx=10,pady=4,sticky='w')
        Total_Labels.append(Total_Label)
        Button(ProductsFrame,image=Trash_PIC,text='Delete', bg='#F4D35E',command=lambda Index=i: Delete_Product(Index)).grid(row=i,column=5,sticky='w')
        TotalPrice_Label = Label(CartPageFrame, text='Total : '+str(Total.get()), bg='#EE964B')
        TotalPrice_Label.grid(row=4, column=0, columnspan=3, pady=10, sticky='nsew')

    ProductsFrame.update_idletasks()
    CanvasFrame.config(scrollregion=CanvasFrame.bbox('all'))
    
    TotalPrice_Label = Label(CartPageFrame, text='Total : '+str(Total.get()), bg='#F4D35E')
    TotalPrice_Label.grid(row=4, column=0, columnspan=3, pady=10, sticky='nsew')
    Button(CartPageFrame, text='Checkout', bg='#b9dded', command=lambda: Checkout()).grid(row=5, column=0, columnspan=3, pady=10, sticky='nsew')
    CartPageFrame.grid(row=0, column=0, columnspan=4, rowspan=4, sticky='news')
    
    def UpdateItem(i,Total,TotalPrice_Label):
        Product = CartList[i]
        Quantity = int(Quantity_Vars[i].get())
        Total_Price_Per_Item = Product[5] * Quantity
        Prev_Total_Price_Per_Item = int(Total_Labels[i].cget('text').split(': ')[1])
        New_Total = int(Total.get() or 0) - Prev_Total_Price_Per_Item + Total_Price_Per_Item
        Total.set(str(New_Total))
        TotalPrice_Label.configure(text='Total : ' + str(New_Total))
        Total_Labels[i].configure(text='ราคารวมของสินค้า : ' + str(Total_Price_Per_Item))

def Checkout() :
    global CheckoutFrame , Payment_Method , Discount_Label , Total_Label , Discount_Button , Total_Value , Vat_Amount , Total_After_Vat , Payment_Method_Button
    CheckoutFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    CheckoutFrame.rowconfigure((0,1,2,3,4,5),weight=1)
    CheckoutFrame.columnconfigure((0,1),weight=1)

    Total_Value = float(Total.get())
    Vat_Amount = round(float(Total_Value * 0.07), 2)
    Total_After_Vat = round(Total_Value + Vat_Amount + Discount.get(), 2)
    
    Button(CheckoutFrame,text='Cancel',bg='#F4D35E',command=lambda:ChangePage(CheckoutFrame)).grid(row=0,column=0,columnspan=2,sticky="news")
    Label(CheckoutFrame,text='Price : ',bg='#EE964B').grid(row=1,column=0,sticky='e',padx=10,pady=5)
    Label(CheckoutFrame,text=Total.get(),bg='#EE964B').grid(row=1,column=1,sticky='w',padx=10,pady=5)
    Label(CheckoutFrame,text='Vat 7% : ',bg='#EE964B').grid(row=2,column=0,sticky='e',padx=10,pady=5)
    Label(CheckoutFrame,text=Vat_Amount,bg='#EE964B').grid(row=2,column=1,sticky='w',padx=10,pady=5)
    Label(CheckoutFrame,text='Discount : ',bg='#EE964B').grid(row=3,column=0,sticky='e',padx=10,pady=5)
    Discount_Label = Label(CheckoutFrame,text=Discount.get(),bg='#EE964B')
    Discount_Label.grid(row=3,column=1,sticky='w',padx=10,pady=5)
    Label(CheckoutFrame,text='Total : ',bg='#EE964B').grid(row=4,column=0,sticky='e',padx=10,pady=5)
    Total_Label = Label(CheckoutFrame,text=Total_After_Vat,bg='#EE964B')
    Total_Label.grid(row=4,column=1,sticky='w',padx=10,pady=5)
    Payment_Method_Button = Button(CheckoutFrame,text='Select Payment Method : '+Payment_Method.get(),bg='#F4D35E',command=lambda:Select_Payment())
    Payment_Method_Button.grid(row=5,columnspan=2,sticky='news')
    Discount_Button = Button(CheckoutFrame,text='Enter Discount : '+Discount_Enter.get(),bg='#F4D35E',command=lambda:PromotionPage())
    Discount_Button.grid(row=6,columnspan=2,sticky='news')
    Button(CheckoutFrame,text='Confirm Payment',bg='#F4D35E',command=lambda:Payment_Successful()).grid(row=7,columnspan=2,sticky='news')
    
    CheckoutFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')
    
def PromotionPage() :
    global EnterPromo , PromotionFrame
    EnterPromo = StringVar()
    
    PromotionFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    PromotionFrame.rowconfigure((0,1,2),weight=1)
    PromotionFrame.columnconfigure((0,1),weight=1)
    
    Button(PromotionFrame,text='Cancel',bg='#F4D35E',command=lambda:ChangePage(PromotionFrame)).grid(row=0,column=0,columnspan=2,sticky='news')
    DiscountEntry = Entry(PromotionFrame,bg='#EE964B',fg='black',textvariable = EnterPromo)
    DiscountEntry.grid(row=1,column=0,columnspan=2,sticky='news')
    Button(PromotionFrame,text='Confirm',bg='#F4D35E',command=lambda:CheckPromotion()).grid(row=2,column=0,columnspan=2,sticky='news')
    
    PromotionFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')
    
def CheckPromotion() :
    sql = "SELECT * FROM Promotion Where Code = ?"
    cursor.execute(sql,[EnterPromo.get()])
    SearchPromotion = cursor.fetchone()
    if SearchPromotion :
        Discount_Enter.set(EnterPromo.get())
        Discount.set(SearchPromotion[1])
        Total_After_Vat = round(Total_Value + Vat_Amount + Discount.get(), 2)
        Discount_Button.configure(text='Enter Discount : '+Discount_Enter.get())
        Discount_Label.configure(text=Discount.get())
        Total_Label.configure(text=Total_After_Vat)
        ChangePage(PromotionFrame)
    else :
        messagebox.showwarning("Admin:", "Invaild Code")

def Select_Payment() :
    global PaymentFrame , Payment_Method
    PaymentFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    PaymentFrame.rowconfigure((0,1,2,3,4,5,6),weight=1)
    PaymentFrame.columnconfigure((0,1),weight=1)

    Button(PaymentFrame,text='Cancel',bg='#F4D35E',command=lambda:ChangePage(PaymentFrame)).grid(row=0,column=0,sticky='w')
    Label(PaymentFrame,text='Payment Method',bg='#EE964B').grid(row=1,columnspan=2)
    
    Button(PaymentFrame,text='QR Prompt Pay',bg='#F4D35E',width=30,command=lambda:(Payment_Method.set('QR Prompt Pay'),ChangePage(PaymentFrame))).grid(row=2,column=0,columnspan=2)
    Button(PaymentFrame,text='Paypal',bg='#F4D35E',width=30,command=lambda:(Payment_Method.set('Paypal'),ChangePage(PaymentFrame))).grid(row=3,columnspan=2)
    Button(PaymentFrame,text='Credit Card',bg='#F4D35E',width=30,command=lambda:(Payment_Method.set('Credit Card'),ChangePage(PaymentFrame))).grid(row=4,columnspan=2)
    Button(PaymentFrame,text='Mobile Banking',bg='#F4D35E',width=30,command=lambda:(Payment_Method.set('Mobile Banking'),ChangePage(PaymentFrame))).grid(row=5,columnspan=2)
    Button(PaymentFrame,text='On Delivery',bg='#F4D35E',width=30,command=lambda:(Payment_Method.set('On Delivery'),ChangePage(PaymentFrame))).grid(row=6,columnspan=2)
    
    PaymentFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')
    
def Payment_Successful() :
    global SuccessfulFrame
    SuccessfulFrame = Frame(root,bg='#e09970', bd=7, relief='ridge')
    SuccessfulFrame.rowconfigure((0,1,2),weight=1)
    SuccessfulFrame.columnconfigure((0),weight=1)
    
    items_str = ""
    for Item, QTY_Var in zip(CartList, Quantity_Vars):
        QTY = QTY_Var.get()
        Item_QTY = Item + (QTY,)
        Item_QTY = list(Item_QTY)
        Item_QTY[6] -= Item_QTY[7]
        Item_QTY = tuple(Item_QTY)
        ForInsert.append(Item_QTY)
        items_str += f"{Item_QTY[1]} ({Item_QTY[7]}), "
        
        UPDATESTOCK = "UPDATE ItemData SET Stock = ? WHERE Item_ID = ?"
        cursor.execute(UPDATESTOCK, [Item_QTY[6],Item_QTY[0]])
        conn.commit()
        
    items_str = items_str.rstrip(", ")
    
    sql = "SELECT MAX(Order_ID) FROM Coming_Order"
    cursor.execute(sql)
    result = cursor.fetchone()
    if str(result[0]) == 'None' :
        Next_Order_ID = 1
    else :
        Next_Order_ID = int(result[0]) + 1
    sql = "INSERT INTO Coming_Order (Order_ID, ITEM, Payment, Price , Status) VALUES (?, ?, ?, ? , ?)"
    cursor.execute(sql, [Next_Order_ID, items_str, Payment_Method.get(), Total_After_Vat , 'Incomplete'])
    conn.commit()
    
    Label(SuccessfulFrame,text='Payment\nCompelete',bg='#e09970').grid(row=0,column=0,sticky='s')
    Button(SuccessfulFrame,text='Go back to MainPage',bg='#e09970',command=lambda:(ChangePage(SuccessfulFrame,PaymentFrame,CheckoutFrame,CanvasFrame,CartPageFrame),CartList.clear(),Discount.set(0) , Payment_Method.set('On Delivery') , Discount_Enter.set('None'))).grid(row=1,column=0,sticky='n')
    Label(SuccessfulFrame,text='',bg='#e09970').grid(row=2,column=0)
    
    SuccessfulFrame.grid(row=1,column=1,columnspan=2,rowspan=2,sticky='news')
    
def ProfilePage() :
    global ProfileFrame
    ProfileFirstName , ProfileLastName , ProfileUsername , ProfilePassword , ProfileAddress , ProfileEmail = StringVar() , StringVar() , StringVar() , StringVar() , StringVar() , StringVar()

    ProfileFrame = Frame(root,bg='#EE964B', bd=7, relief='ridge')
    ProfileFrame.rowconfigure((0,1,2,3,4,5,6,7),weight=3)
    ProfileFrame.columnconfigure((0,1,2,3),weight=1)
    
    Button(ProfileFrame,text='Cancel',bg='#F4D35E',command=lambda:ChangePage(ProfileFrame)).grid(row=0,column=0,columnspan=4,sticky="nw")
    Label(ProfileFrame,image=proimg,bg='#EE964B').grid(row=1,rowspan=3,column=0)
    
    Label(ProfileFrame,text='Username :',bg='#EE964B').grid(row=1,column=1,sticky='e')
    EditUsername = Entry(ProfileFrame,bg='#EBEBD3',textvariable = ProfileUsername)
    EditUsername.grid(row=1,column=2,columnspan=2,sticky="w")
    ProfileUsername.set(Result[0])

    Label(ProfileFrame,text='Password :',bg='#EE964B').grid(row=2,column=1,sticky='e')
    EditPassword = Entry(ProfileFrame,bg='#EBEBD3',textvariable = ProfilePassword,show='*')
    EditPassword.grid(row=2,column=2,columnspan=2,sticky="w")

    Label(ProfileFrame,text='FirstName :',bg='#EE964B').grid(row=3,column=1,sticky='e')
    EditFirstName = Entry(ProfileFrame,bg='#EBEBD3',textvariable=ProfileFirstName)
    EditFirstName.grid(row=3,column=2,columnspan=2,sticky="w")
    ProfileFirstName.set(Result[2])

    Label(ProfileFrame,text='LastName :',bg='#EE964B').grid(row=4,column=1,sticky='e')
    EditLastName = Entry(ProfileFrame,bg='#EBEBD3',textvariable=ProfileLastName)
    EditLastName.grid(row=4,column=2,columnspan=2,sticky="w")
    ProfileLastName.set(Result[3])

    Label(ProfileFrame,text='Address :',bg='#EE964B').grid(row=5,column=1,sticky='e')
    EditAddress = Entry(ProfileFrame,bg='#EBEBD3',textvariable = ProfileAddress)
    EditAddress.grid(row=5,column=2,columnspan=2,sticky="w")
    ProfileAddress.set(Result[5])

    Label(ProfileFrame,text='Email:',bg='#EE964B').grid(row=6,column=1,sticky='e')
    EditEmail = Entry(ProfileFrame,bg='#EBEBD3',textvariable = ProfileEmail)
    EditEmail.grid(row=6,column=2,columnspan=2,sticky="w")
    ProfileEmail.set(Result[4])

    Button(ProfileFrame,text='Update',bg='#EBEBD3',width=15,command=lambda:Update_Click()).grid(row=7,column=0,columnspan=4)
    
    ProfileFrame.grid(row=0,column=0,columnspan=4,rowspan=4,sticky='news')
    
    def Update_Click() :
        if EditUsername.get() == "" :
            messagebox.showwarning("Admin: ","Please enter Username")
            EditUsername.focus_force()
        elif EditPassword.get() == "" :
            messagebox.showwarning("Admin: ","Please enter Password")
            EditPassword.focus_force()
        elif EditFirstName.get() == "" :
            messagebox.showwarning("Admin: ","Please enter FirstName")
            EditFirstName.focus_force()
        elif EditLastName.get() == "" :
            messagebox.showwarning("Admin: ","Please enter LastName")
            EditLastName.focus_force()
        elif EditEmail.get() == "" :
            messagebox.showwarning("Admin: ","Please enter Email")
            EditEmail.focus_force()
        elif EditAddress.get() == "" :
            messagebox.showwarning("Admin: ","Please enter Address")
            EditAddress.focus_force()
        else:
            if EditPassword.get() == Result[1] :
                sql = "UPDATE UserData SET Username=?, Password=?, FirstName=?, LastName=?, Email=?, Address=? WHERE UserID=?"
                cursor.execute(sql, [EditUsername.get(), EditPassword.get(), EditFirstName.get(), EditLastName.get(), EditEmail.get(), EditAddress.get(), Result[7]])
                conn.commit()
                messagebox.showinfo("Admin:", "Updated your data successfully")
                ChangePage(ProfileFrame)
            else:
                messagebox.showwarning("Admin:", "Incorrect a password\n Please try again")
        
Start = 0
END = 0

CartList = []
Quantity_Vars = []
Total_Labels = []
ForInsert = []

createconnection()
root = mainwindow()

SC_PIC = PhotoImage(file='Image/img1.png').subsample(15,15)
Profile_PIC = PhotoImage(file='Image/img2.png').subsample(15,15)
Food_PIC =  PhotoImage(file='Image/Food.png')
Drink_PIC = PhotoImage(file='Image/Drink.png')
Med_PIC = PhotoImage(file='Image/Med.png')
Snack_PIC = PhotoImage(file='Image/Snack.png')
proimg = PhotoImage(file='Image/img2.png').subsample(3,3)
Search_PIC = PhotoImage(file='Image/SearchIcon.png').subsample(5,5)
Trash_PIC = PhotoImage(file='Image/Trash.png').subsample(10,10)

Total = StringVar()
Discount = IntVar()
Discount.set(0)
Payment_Method = StringVar()
Payment_Method.set('On Delivery')
Discount_Enter = StringVar()
Discount_Enter.set('None')

PaymentFrame = None
SuccessfulFrame = None
SelectOrderPage = None

LoginPage()
root.mainloop()
cursor.close()
conn.close()