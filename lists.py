regions = ["us-east-1", "us-east-2"]
print ("Regions Deployed:", regions)

regions.append("us-west-1")
print ("Regions Deployed:", regions)

regions.remove("us-east-2")
print ("Regions Deployed:", regions)

if not "us-east-2" in regions:
    print("adding us-east-2 to regions")
    regions.append("us-east-2")
else:
    print("us-east-2 is already in the list")

print ("Regions Deployed:", regions)

regions.sort()
print ("Sorted Regions Deployed:", regions)

print("First two regions: ", regions[0:2])

num_regions = len(regions)

print("The number of regions: ", num_regions)

first_region = regions[0]
last_region = regions[-1]

print("First Region: ", first_region)
print("Last Region: ", last_region)