#!/bin/sh
#****************************************************************#
# ScriptName: perfcompare.sh
# Author: $SHTERM_REAL_USER@alibaba-inc.com
# Create Date: 2023-06-15 11:50
# Modify Author: $SHTERM_REAL_USER@alibaba-inc.com
# Modify Date: 2023-06-15 11:50
# Function: 
#***************************************************************#

if [ $# -eq 0 ]; then
    echo "Usage: $0 [trace|parse] [options]"
    exit 1
fi

if [ $1 == "parse" ]; then
    python3 aparse/aparse.py ${@:2}
elif [ $1 == "trace" ]; then
    cd atrace && sh atrace.sh ${@:2}
    cd ..
else
    echo "Usage: $0 [trace|parse] [options]"
    exit 1
fi
