ec2_instance_info = [
{
    "InstanceId": "i-1234567890abcdef0",
    "InstanceType": "t2.micro",
    "State": {
        "Code": 16,
        "Name": "running"
    },
    "PublicIpAddress": "1.2.3.4"
},
{
    "InstanceId": "i-0987654321fedcba0",
    "InstanceType": "t2.small",
    "State": {
        "Code": 80,
        "Name": "stopped"
    },
    "PublicIpAddress": "1.2.3.5"
}
]

print(ec2_instance_info[0]['InstanceId'])
print(ec2_instance_info[0]['InstanceType'])
print(ec2_instance_info[0]['State']['Name'])
print(ec2_instance_info[0]['State']['Code'])
print(ec2_instance_info[0]['PublicIpAddress'])