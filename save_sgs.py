import boto3
import json
import sys
from botocore.exceptions import ClientError

ec2 = boto3.client("ec2", region_name = "eu-west-2")
paginator = ec2.get_paginator("describe_security_groups")

sgs = []

try:
    for page in paginator.paginate():
        for sg in page["SecurityGroups"]:
            sgs.append(sg)
    print(f"sgs collected successfully", file=sys.stdout)
except ClientError as e:
    print(f" AWS Service Error: {e}", file=sys.stderr) 
    sys.exit(1)

with open("sgs_live.json", "w") as f:
    json.dump(sgs, f, indent=2, default=str)
    
print(f" Saved {len(sgs)} security groups to sgs_live.json")