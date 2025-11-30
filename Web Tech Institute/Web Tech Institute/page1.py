print("‍🌐👩🏽‍💻Web Tech institute:\n")
import page6
n=input("Enter your Name:\n")

page6.otp()
c=input("E-mail:\n")

mode=input("Choose Mode Of Learning:1. ONLINE or 2. OFFLINE\n")
if mode=="1":
  print("You Will Be Select The ONLINE Mode.\n"
        "Class Will Be Start In Via Google Meet.\n")
elif mode=="2":
  print("You Will Be Select The OFFLINE Mode.\n"
        "Class Will Be Start As Per Your Selected Time.\n")
else:
  print("Invalid mode. Please Enter 1 or 2")      
  exit()     
print("choose your wise\n")
print("1. Do you need our guidence?\n"
      "or\n"
      "2. Did you choose the domain already?\n")
ch=int(input("Enter your choice"))
if ch==1:
    import page2
    page2.qual()
elif ch==2:
    import page5
    page5.sel()
