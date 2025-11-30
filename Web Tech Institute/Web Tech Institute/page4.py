def fess():
  
     print("\nfess details\n")

     fe=int(input("Pay fees through,\n"
               "1. online mode\n"
               "or\n"
               "2. Offline Mode.\n"))
     if fe==1:
       print("The Total fees for Course:36,500\n"
             "1. You Will Pay in Single time.\n "
             "otherwise choose\n"
             "2. Installment Option\n")
       pay=int(input("Your choice:\n"))
       if pay==1:
       
          up=input("enter your upi:\n")
          print("The Payment Sucessfully Shared.👏\n"
               "Your Registration is confirmed.🤩\n")
       elif pay==2:

          up=input("enter your upi:\n")
          print("The First EMI Sucessfully Shared.👏🏿\n"
               "Your Registration is confirmed.🤩\n")

     elif fe==2:
          print("visit our Institute and pay the fees.\n"
             "You can either pay the full amount.\n"
             "or choose EMI Option.\n"
             "And then Your registration will be confirmed.")
fess()
