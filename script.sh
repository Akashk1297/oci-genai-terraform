#/bin/bash

which python
if [ "$?" -ne 0 ];then
    which python3
    if [ "$?" -eq 0 ];then
        python_version="python3";
    else
        brew install python3
    fi
else
    python_version="python";
fi

$python_version -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install langchain langchain-community
pip install oci

# run the gen-ai validator
$python_version code.py