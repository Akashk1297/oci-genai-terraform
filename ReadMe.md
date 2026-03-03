# GenAI-based Terraform IaC Security Validator

## Problem
Terraform modules across various environments had:
- Open security groups
- Over-permissioned IAM roles
- Non-compliant tagging
- Hardcoded values


## Solution Architecture
A shell script (script.sh) will create a virtual python env, install dependencies and run the gen-ai tool(code.py).
The chat model is built using OCI Gen AI service and LLM provider "meta".
It has a limit of 2000 tokens but can be increased as required.
The terraform code is present locally and can also be cloned from version control if necessary.

## Prompt:
```Analyze the code and look for bugs, issues, defects, compliance violations and also suggest improvements as necessary.```

## Impact
- Improved security posture
- Reduced review effort by architects
- Prevented production misconfigurations
- Code analyze and improve.

## Run:
```
chmod 755 script.sh
./script.sh
```

## Note:
- This code is created and tested on Mac OS.
- Few values need to be replaces in script code.py.