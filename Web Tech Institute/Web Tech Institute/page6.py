def otp():
  from twilio.rest import Client
  sid = "AC5edeae8f8df00776739b8dae56129fcd"
  token = "30df97c2e98ba339aea96f977ba59e10"
  verify = "VAfe16ec0aaf18fbf401a7b47be7b5a0ab"

  a = Client(sid,token)
  b = input("Ph. Number 📞 (include +91):\n")


  verification = a.verify.v2.services(verify).verifications.create(to=b,channel="sms")

  print(" OTP sent to your phone.")

  otp_input = input("Enter the OTP you received:\n")


  check = a.verify.v2.services(verify).verification_checks.create(to=b,code=otp_input)
    

  if check.status == "approved":
    print("✅ Valid Ph.Number & OTP Verified\n")
  else:
    print("❌ Invalid OTP. Exiting.")
    exit()
