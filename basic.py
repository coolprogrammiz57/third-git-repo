name = input("Enter your name: ")
age = int(input("Enter your age: "))
colour = input("Enter your favourite colour: ")

final_message = f"\nHi {name.title()}, you are {age} years old and your favourite colour is {colour}.\nIt's good meeting you 😉!"

print(final_message)

print("\n\n\033[31mGenerating report for eligibility to drive legally...\033[0m")

if age >= 18:
    print("\n\t✅ You are eligible to drive.")
else:
    print("\n\t❌ You are not eligible to drive.")

if age >= 100:
    print("\n\t🎉 Wow! You're a legend on the road!")
elif age <= 10:
    print("\n\t🧒 You're too young to drive. Enjoy being a kid!")
    
