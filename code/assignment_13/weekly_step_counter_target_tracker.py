"""
Assignment 13: Weekly Step Counter
Weekly Step Counter & Target Tracker

Problem Statement:
Accept the number of steps walked on each of 7 days, display the total,
average and highest step count, and check on which days the 8,000-step
target was achieved.
"""

steps = []

# Accept daily step counts for 7 days and store them in a list
for day in range(1, 8):
    count = int(input(f"Enter steps walked on Day {day}: "))
    steps.append(count)

# Calculate total and average daily steps
total_steps = sum(steps)
average_steps = total_steps / len(steps)

# Find the day with the highest step count
highest_steps = max(steps)
highest_day = steps.index(highest_steps) + 1

print("\n--- Weekly Step Summary ---")
print(f"Total Steps Walked  : {total_steps}")
print(f"Average Daily Steps : {average_steps:.2f}")
print(f"Highest Step Count  : {highest_steps} steps (Day {highest_day})")

# Display daily target achievement and count how many days met the target
target_days = 0
print("\n--- Daily Target Check (8,000 Steps) ---")

for i in range(len(steps)):
    if steps[i] >= 8000:
        print(f"Day {i + 1} ({steps[i]} steps): Target Achieved")
        target_days += 1
    else:
        print(f"Day {i + 1} ({steps[i]} steps): Target Not Achieved")

print(f"\nTotal Days Target Achieved: {target_days} out of 7")
