# Dictionaries
# - Store and retrieve information
# - Key and Values

# EC2
ec2_instance = {
    "InstanceID": "i-123456abcde",
    "InstanceType": "t3.micro",
    "State": "running",
    "PrivateIpAddress": "203.0.111.2"
}

print(ec2_instance)
print()
print("Accessing individual properties")
print(ec2_instance["InstanceID"])
print(ec2_instance.get("PrivateIpAddress", "No Private Ip Address"))
print(ec2_instance.get("PublicIpAddress", "No Public Ip Address"))

# Adding a new key-value pair
ec2_instance["PublicIpAdress"] = "0.0.10.0"

# Updating State
ec2_instance["State"] = "stopped"

print()
print(ec2_instance)

ec2_instance.pop("InstanceID")
print(ec2_instance)

del ec2_instance["State"]
print(ec2_instance)