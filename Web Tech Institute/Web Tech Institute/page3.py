def time():
  print("\n🕛Timing:\n"
              "1. 9AM to 11AM\n"
              "2. 11AM to 1PM\n"
              "3. 2PM to 4PM\n"
              "4. 4PM to 6PM\n"
              "5. 6PM to 8PM\n")
  ti=int(input("enter a time:\n"))
  if ti==1 or ti==2 or ti==3 or ti==4 or ti==5:
          print("Select your staff:\n")
          print("1. 👩🏽‍🏫Nivetha\n"
                "2. 👨🏽‍🏫Pravin\n"
                "3. 👨🏽‍🏫Aravindh\n"
                "4. 👩🏽‍🏫Janani\n"
                "5. 👩🏽‍🏫Swetha\n"
                "6. 👨🏽‍🏫Naveen\n")
          st=int(input("Select wanted staff:\n"))
          if st==1:
              print(" Your trainer will be Nivetha")
              import page4
              page4.fess()
          elif st==2:
              print(" Your trainer will be Pravin")
              import page4
              page4.fess()
          elif st==3:
              print("Your trainer will be Aravindh")
              import page4
              page4.fess()
          elif st==4:
              print("Your trainer will be Janani")
              import page4
              page4.fess()
          elif st==5:
              print("Your trainer will be Swetha")
              import page4
              page4.fess()
          elif st==6:
              print("Your trainer will be Naveen")
              import page4
              page4.fess()
