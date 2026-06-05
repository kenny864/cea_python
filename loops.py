import time
import random

regions = ["us-east-1", "us-east-2", "us-west-1", "us-west-2", "eu-east-1", "eu-east-2"]

for region in regions:
    print("Checking deployed status in region: ", region)

print("Complete")

print()
print()

states = ["pending", "pending","pending","pending","running"]

attempts = 0

ec2_state = "pending"

while attempts < 5:
    if ec2_state == "running":
        break
    ec2_state = random.choice(states)
    print(ec2_state)    
    attempts += 1
    time.sleep(1)

if ec2_state == "running":
    print("state is running")
else:
    print("state did not run in time")