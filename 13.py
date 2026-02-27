def movie_ticket_booking():
    n=int(input("Enter number of person :"))
    print("Number of person : ",n)
    base_price=500
    dis=[]
    price=[]
    for i in range(n):
        try:
            print(i+1)
            age=int(input("Enter your age : "))
            print("Age is :",age)
            if_student=input("Are you a student ?(yes/no) :")
            print("Student : ", if_student)
            show_time=input("Enter show time :(Morning/Noon/Enening)")
            print("Show time : ",show_time)
        except ValueError:
            print("Invalid Input.")
            return
        discounts=[]
        if age < 12:
            discounts.append(30)
        elif age > 60:
            discounts.append( 25)
    
        if if_student=="yes":
            student_id=input("Enter student id (----/---/--):").strip()
            if student_id.startswith("DCPG/") and student_id.endswith("/25"):
                try:
                    middle_part = student_id.split('/')[1]
                    if middle_part.isdigit():
                        discounts.append(20)
                    else:
                        print("Invalid Studeny Id")
                except ValueError:
                    print("Invalid Student Id")
            else:
                print("Invalid Student Id.")
        else:
            print("Not a student.")
        try:
            if show_time=="Morning":
                discounts.append(20)
            elif show_time=="Noon":
                discounts.append(10)
            elif show_time=="Evening":
                discounts.append(5)
        except ValueError:
            print("Invalid input")
        discount=sum(discounts)*0.01*base_price
        ticketprice=base_price-discount
        dis.append(discount)
        price.append(ticketprice)
    print("Total discount amount ; ",sum(dis))
    print("Total ticket amount : ",sum(price))
    print("GST :",n*0.18*base_price)
    print("GST + Total amount : ",sum(price)+n*0.18*base_price)
if __name__=="__main__":
    movie_ticket_booking()
