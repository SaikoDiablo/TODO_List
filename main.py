to_do = []
task = input("What is your tasks for today?: ")
to_do.append(task)
add= input("Do you want to add more tasks? 'Yes' or 'No ': ").lower()

while add == "yes":
    task = input("What is your tasks for today?: ")
    to_do.append(task)
    add = input("Do you want to add more tasks? 'Yes' or 'No ': ").lower()

print(f"Your tasks for today: ")
for task in to_do:
    print(f"- {task}")


