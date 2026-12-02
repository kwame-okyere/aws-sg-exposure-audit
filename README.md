# AWS Security Group Exposure Audit

## Overview

A Python-based security auditing tool that analyses AWS EC2 security groups to identify potentially risky inbound rules, untagged security groups and security groups without inbound rules.

The project demonstrates AWS networking, cloud security, Python automation, API pagination, exception handling and Git version control.

## Features

- Collects AWS security group information using Boto3 and API pagination.
- Detects inbound rules allowing unrestricted IPv4 access (`0.0.0.0/0`).
- Identifies critical exposures involving SSH, RDP and rules without port restrictions.
- Identifies security groups without inbound rules.
- Identifies untagged security groups.
- Generates a structured JSON audit report.
- Returns a non-zero exit status when critical exposures are detected.
- Supports offline demonstration using simulated AWS security group data.

## Repository Structure

| File | Purpose |
|---|---|
| `save_sgs.py` | Collects security group information from AWS |
| `sg_audit.py` | Analyses security groups and generates an audit report |
| `make_test_sgs.py` | Generates simulated security group data |
| `sgs_test.json` | Simulated security group inventory |
| `.gitignore` | Excludes live inventories, generated reports and temporary files |

## Prerequisites

- Python 3
- Boto3 for live AWS data collection only
- Configured AWS authentication for live collection
- IAM permission to perform `ec2:DescribeSecurityGroups`

The offline demonstration requires no AWS account, credentials or third-party Python libraries.

## Run the Offline Audit

Generate the simulated security group inventory:

```bash
python3 make_test_sgs.py
```

Execute the audit:

```bash
python3 sg_audit.py
```

Check the exit status:

```bash
echo $?
```

## Verified Example Output

```text
Security groups checked: 6
World-open inbound rules: 4 (critical: 3)
SGs with no inbound rules: 1 -> ['sg-empty']
Untagged SGs: 4 -> ['sg-ssh', 'sg-range', 'sg-all', 'sg-empty']
Report saved to sg_audit.json
RESULT: FAIL - critical exposure found
```

Expected exit status: `1`.

The failure result is intentional because the simulated inventory contains critical security exposures.

## Severity Classification

| Condition | Severity |
|---|---|
| Public rule without a FromPort value | CRITICAL |
| Public port range includes port 22 (SSH) | CRITICAL |
| Public port range includes port 3389 (RDP) | CRITICAL |
| Other public IPv4 inbound rules | INFO |

These classifications represent the project's defined audit policy rather than a comprehensive security risk assessment.

## Exit Codes

| Exit code | Meaning |
|---|---|
| 0 | No critical exposures detected |
| 1 | Critical exposures detected or a handled execution error occurred |

Exit codes allow the audit to be integrated into future automated security checks and CI/CD pipelines.

## Live AWS Data Collection

Install Boto3 if required:

```bash
python3 -m pip install boto3
```

With appropriate AWS authentication and read-only permissions configured, run:

```bash
python3 save_sgs.py
```

The collector retrieves security groups from the `eu-west-2` region and saves the inventory to `sgs_live.json`.

The audit currently defaults to `sgs_test.json`. To analyse live data, the `DATA_FILE` variable in `sg_audit.py` must be updated locally.

## Security Considerations

- No AWS credentials are hardcoded.
- Live collection uses a read-only AWS API operation.
- Live inventory files and generated audit reports are excluded from Git.
- The repository contains fictional security group data for demonstration purposes.
- Public security group rules do not necessarily establish actual internet reachability. Routing, public addressing, network ACLs and other controls must also be considered.

## Known Limitations

- IPv6 exposure detection is not currently implemented.
- Severity classification does not explicitly evaluate IP protocols.
- AWS region and input filename are hardcoded.
- The audit assumes the expected AWS security group JSON structure.
- Existing live inventory files may become stale if subsequent collection fails.
- Automated testing of AWS exception handling has not yet been implemented.

## Validation Status

The offline audit has been executed successfully against six simulated security groups. The reported findings and exit status matched the expected results.

The live collection script has passed Python syntax verification. Its AWS exception-handling behaviour has not yet been independently verified at runtime.

## Future Improvements

- Configurable AWS region and input filename.
- IPv6 and protocol-aware exposure detection.
- Automated unit tests and simulated AWS API failures.
- CI/CD integration for automated security checks.