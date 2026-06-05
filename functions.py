import random

def generate_random_suffix():
    ascii_list = []
    valid = list(range(48, 91))
    del valid[10:17]
    for i in range(5):
        code = random.choice(valid)
        ascii_list.append(code)
    return bytes(ascii_list).decode("ascii")

def generate_bucket_name(project_name):
    return project_name + "-bucket-" + generate_random_suffix()

bucket_name = generate_bucket_name("Cloud")
print("Bucket Name: ", bucket_name)