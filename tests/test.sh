#!/bin/bash
pip install pytest==7.4.0 requests==2.31.0 --quiet

pytest /tests/test_outputs.py -rA -v --tb=short

if [ $? -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
