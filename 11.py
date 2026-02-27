room=[0,"Standerd","Deluxe","suite"]
room_type = int(input("Room type (standard/deluxe/suite) for (1/2/3): "))
days = int(input("Days: "))
people = int(input("People: "))
print("Roon Type          :",room[room_type])
print("Number of Days     :",days)
print("Number of People   :",people)
if room_type == 1:
    price = 100
    max_people = 2
elif room_type == 2:
    price = 150  
    max_people = 3
else:
    price = 250
    max_people = 4
total = price * days
print("Base Cost          :",total)
if days > 7:
    total_ = total * 0.9 
elif days > 3:
    total_ = total * 0.95  
print("Total dicsount     :",total-total_)

if people > max_people:
    extra = people - max_people
    total_ += extra * 20 * days
    print("Extra Charge       :",extra*20*days)

# Output
print(f"\nTotal Cost: ${total_:.2f}")