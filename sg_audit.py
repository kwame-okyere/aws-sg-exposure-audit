
import json
import sys
DATA_FILE = "sgs_test.json"
try:
    with open(DATA_FILE, "r") as f:
        sgs = json.load(f)
except FileNotFoundError:
    print(f" {DATA_FILE} can not be found")
    sys.exit(1)
except json.JSONDecodeError as e:
    print(f"{DATA_FILE} has a wrong format: {e} ")
    sys.exit(1)
    
def get_severity(from_port, to_port):
    if from_port is None:
        return "CRITICAL"
    elif from_port <= 22 <= to_port:
        return "CRITICAL"
    elif from_port <= 3389 <= to_port:
        return "CRITICAL"
    else:
        return "INFO"
    
def find_world_open_rules(sgs):
    open_to_world = []
    for sg in sgs:
        for rule in sg["IpPermissions"]:
            to_port = rule.get("ToPort")
            from_port = rule.get("FromPort")
            if from_port is None:
                port_range = "all"
            elif from_port == to_port:
                port_range = str(from_port)
            else:
                port_range = f"{from_port}-{to_port}"
            for ip_range in rule["IpRanges"]:
              if ip_range.get("CidrIp") == "0.0.0.0/0":
                  open_to_world.append({"group_id": sg["GroupId"], "group_name": sg["GroupName"],\
                  "cidr": ip_range["CidrIp"], "port_range": port_range, "severity": get_severity(from_port, to_port)})
    return open_to_world

def find_sgs_without_inbound(sgs):
    no_inbound = []
    for sg in sgs:
        if len(sg["IpPermissions"]) == 0:
            no_inbound.append(sg["GroupId"])
    return no_inbound

def find_untagged_sgs(sgs):
    untagged = []
    for sg in sgs:
        if len(sg.get("Tags", [])) == 0:
            untagged.append(sg["GroupId"])
    return untagged

open_rules = find_world_open_rules(sgs)
no_inbound_sgs = find_sgs_without_inbound(sgs)
untagged_sgs = find_untagged_sgs(sgs)

critical_count = 0
for rule in open_rules:
    if rule["severity"] == "CRITICAL":
        critical_count += 1
print(f"Security groups checked: {len(sgs)} \n"
      f"World-open inbound rules: {len(open_rules)} (critical: {critical_count})\n"
      f"SGs with no inbound rules: {len(no_inbound_sgs)} ->  {no_inbound_sgs}\n"
      f"Untagged SGs: {len(untagged_sgs)} ->  {untagged_sgs}")
        

report = {
    "sg_count": len(sgs), "world_open_rules": open_rules, "critical_count": critical_count,
    "no_inbound": no_inbound_sgs, "untagged": untagged_sgs
}
        
with open("sg_audit.json", "w") as f:
    json.dump(report, f, indent=2)
    print("Report saved to sg_audit.json")
    
if critical_count > 0:
    print("RESULT: FAIL - critical exposure found")
    sys.exit(1)
else:
    print("RESULT: PASS")
       
    