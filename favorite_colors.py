colors = []
user = input("Add the first color you like:\n")
colors.append(user)

user2 = input("Do you want to add more colors? Yes, or No:\n").capitalize()
if user2  in ["Yes", "No"]:
   if user2 == "Yes":
      choose = input("Add another color to the list:\n")
      colors.append(choose)

   print("The colors you like are:")
   print(colors)
else:
   print("invalid input, please enter only Yes or No ")