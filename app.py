import sys
from dbhelper import DBhelper
class Flipkart :

 def __init__(self):
    #connect to the database
    self.db = DBhelper()
    self.menu()

 def menu(self):
    
   user_input = input("""
          1. Enter 1 for Register :
          2. Enter 2 for Login 
          3. Anything else to perform :""")
    
   if user_input == "1":
        self.register()

    
   elif user_input =="2":
        self.login()
    
   else:
        sys.exit(1000)


 def login_menu(self);
     input("""
           1. Enter 1 to see the menu"
           2. Enter 2 to edit the menu
           3. Enter 3 to delete the menu
           4. Enter 4 to logout \
     """)

 def register(self):
     name = input("Enter your name")
     email = input("Enter your email")
     password  = input("Enterb your password")

     response = self.db.register(name,email,password)

     if response:
         print("Registration successful")

     else:
         print("Registration failed")
          
     self.menu()


 def login(self):
     email =input("Enter email")
     password = input("Enter password")
     data= self.db.search(email,password)

     if len(data) == 0 :
         print("Incorrect email/Password")
         self.login()
     else:
         print("Hello,data[0][1]")
         self.login_menu()

obj =Flipkart()

