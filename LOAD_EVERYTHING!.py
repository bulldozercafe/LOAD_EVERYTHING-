import sys
import time
import random

total = 100
for i in range(total + 1):
    bar_length = i // 3
    sys.stdout.write("\r")
    sys.stdout.write(f"{i}% " + "-" * bar_length)
    sys.stdout.flush()
    time.sleep(0.01*(random.randint(1, 10)))

print("\nloading complete.")
time.sleep(5)
