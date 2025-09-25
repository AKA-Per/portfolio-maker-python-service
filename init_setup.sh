#!/bin/bash

echo "[`date`]": "START"
if [ -d ".venv/" ] && [ -f ".venv/bin/activate" ] 
then
    echo "[`date`]": "Virtual env exists"
else
    echo "[`date`]": "Creating virtual env"
    python3 -m venv .venv/
fi
echo "[`date`]": "activating env"
source .venv/bin/activate
echo "[`date`]": "installing dependencies"
if [ ! -f "requirements.txt" ]
then
    echo "E: requirements.txt file does not exists." >&2
    # Exit the venv environment
    deactivate
    exit 1
fi
pip install -r requirements.txt
echo "[`date`]": "Creating neccesary template folder and files"
if [ ! -f "template.py" ]
then
    echo "E: template.py file does not exists." >&2
    # Exit the venv environment
    deactivate
    exit 1
fi
python3 template.py

echo "[`date`]": "All task done"
