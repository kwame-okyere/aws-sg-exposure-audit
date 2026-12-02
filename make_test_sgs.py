import json

test_sgs = [
    {"GroupId": "sg-ssh", "GroupName": "ssh-open",
     "IpPermissions": [{"IpProtocol": "tcp", "FromPort": 22, "ToPort": 22,
                        "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}]},

    {"GroupId": "sg-range", "GroupName": "range-open",
     "IpPermissions": [{"IpProtocol": "tcp", "FromPort": 20, "ToPort": 25,
                        "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}]},

    {"GroupId": "sg-all", "GroupName": "all-traffic-open",
     "IpPermissions": [{"IpProtocol": "-1",
                        "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}]},

    {"GroupId": "sg-web", "GroupName": "web",
     "Tags": [{"Key": "Name", "Value": "web"}],
     "IpPermissions": [{"IpProtocol": "tcp", "FromPort": 443, "ToPort": 443,
                        "IpRanges": [{"CidrIp": "0.0.0.0/0"}]}]},

    {"GroupId": "sg-private", "GroupName": "private-ssh",
     "Tags": [{"Key": "Name", "Value": "private"}],
     "IpPermissions": [{"IpProtocol": "tcp", "FromPort": 22, "ToPort": 22,
                        "IpRanges": [{"CidrIp": "10.0.0.0/16"}]}]},

    {"GroupId": "sg-empty", "GroupName": "empty",
     "Tags": [],
     "IpPermissions": []},
]

with open("sgs_test.json", "w") as f:
    json.dump(test_sgs, f, indent=2)
print(f"Saved {len(test_sgs)} test security groups to sgs_test.json")