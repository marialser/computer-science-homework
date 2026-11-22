import time
import random

print("Welcome to the Reaction Time Test!")

input("Press ENTER to start")

reaction_times = []

for i in range(5):

    print("Get ready...")
    time.sleep(random.randint(2, 5))

    print("GO! Press ENTER now!")

    start = time.time()
    input()
    end = time.time()

    reaction = end - start

    reaction_times.append(reaction)

    print("Your reaction time:", round(reaction, 3), "seconds")

average = sum(reaction_times) / len(reaction_times)

print("Test finished!")
print("Your average reaction time:", round(average, 3), "seconds")
print("Thanks for playing!")

