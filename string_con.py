# AWS Account ID
account_id = "1234567890"

# AWS Project
project_name = "cloud_project"

# Create Bucket Name from account id and project name
bucket_name = account_id + "-" + project_name + "-bucket"

# Print result
print("S3 Bucket Name: " + bucket_name);