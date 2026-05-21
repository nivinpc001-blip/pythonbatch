recodres = []
while True:
    
    print("choose operation")
    print("1.Add Record ")
    print("2.List All the Recod")
    print("3.Edit Record")
    print("4.Delete Record")
    print("5.Exit")
    choice = int(input("enter the choice(1-4):"))
    if choice ==1:
        name = input("enter your name:")
        if name == "":
            print("Name can't be empty")
            continue

        
        phone = input("Enter Your phone number :")
        if phone.startswith("+91"):
            continue
        if phone == '':
            print("Phone number can't be empty...")
        elif len(phone)<1:
            print("enter full number")
            continue
        email = input("Enter Youer Email : ")
        if email.endswith("@gmail.com"):
            continue
        if email=="":
            print("Email can't be Empty")

        d = { "phone":phone,"name":name,"email":email}
        recodres.append(d)
        print("Record Added Successfully")
    elif choice ==2:
        if len(recodres) == 0:
            print("No Recordes Fount ")

        else:
            for i in recodres:
                print(i)
    # elif choice ==3:



        
        

    # elif choice == 5:

    # break
    
    # else:
    #     print("invalid choice")
    #   