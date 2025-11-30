def qual():
     print("\nQualification:\n")
     print("School students:\n"
           "or\n"
           "Select your Degree:\n")
     print("1. School Students:\n"
           "or\n"
           "2. Arts & Science\n"
           "3. Software Engineer\n"
           "4. Core Engineer\n"
           "5. Medical background Degree\n")
     op=int(input("Your Option:\n"))
     if op==1 :
            print("1.HTML, CSS, JS\n"
                       "2.Python full course\n")
            op=int(input("Choose wanted course:\n"))
          
            if op==1 or op==2:
                    import page3
                    page3.time()
            else:
                    print("invalid option")
                    exit()
     elif op==2:
            print("1.Full stack web development using python or java\n"
                "2.Cyber Security\n"
                "3.Digital Marketing\n")
            op=int(input("Choose wanted course:\n"))
          
            if op==1 or op==2 or op==3:
                    import page3
                    page3.time()
            else:
                    print("invalid option")
                    exit()
     elif op==3:
            print("1.Mobile app development\n"
               "2.Data Science & AI\n"
               "3.Software testing\n"
                "4.Cloud computing\n")
            op=int(input("choose wanted course:\n"))
            if op==1 or op==2 or op==3  or  op==4:
                    import page3
                    page3.time()
            else:
                    print("invalid option")
                    exit()
     elif op==4:
               print("1.Full stack web development using python or java\n"
               "2.Data Analyst\n"
               "3.E-Commerce\n")
               op =int(input("Choose wanted course:\n"))
               if op==1 or op==2 or op==3:
                    import page3
                    page3.time()
               else:
                    print("invalid option")
                    exit()
               
     elif op==5:
               print("1.Health and Data Analyst\n"
               "2.Medical coding/Billing\n"
               "3.Medical Software Support\n")
               op=int(input("Choose wanted course:\n"))
               if op==1 or op==2 or op==3:
                    import page3
                    page3.time()
               else:
                    print("invalid option")
                    exit()
     else:
             print("invalid choice")
             exit()
