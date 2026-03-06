#part4

Name   = "Monica Sarpong"
Age    = 28
Cohort = 4
Favorite_Topic = "Python programming"
Current_week   = 4

Name = Name.upper()
fav_replace = Favorite_Topic.replace("Loops","programming")

weeks_left = 12 - Current_week

print("ID CARD")

print(f"Name : {Name}")
print(f"Age  : {Age}")
print(f"Cohort : {Cohort}")
print(f"Favorite Topic : {Favorite_Topic}")
print(f"Current week   : {Current_week}")

print("==================================")
print(f"Weeks left in program : {weeks_left}")
print("===================================")
