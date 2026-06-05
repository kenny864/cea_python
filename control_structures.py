import random
running_states = ["running", "stopped", "random"]

instance_state = running_states[random.randrange(len(running_states))]

print(instance_state)

if instance_state == "running":
    print("Instance is running")
elif instance_state == "stopped":
    print("Instance has stopped")
else:
    print("Unexpected instance state")

public_access_block = random.choice([True, False])

if public_access_block:
    print("s3 bucket is secured")
else:
    print("s3 bucket is not secured")