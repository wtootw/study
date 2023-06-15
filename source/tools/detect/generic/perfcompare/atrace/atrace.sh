#!/bin/sh
#****************************************************************#
# ScriptName: atrace.sh
# Author: $SHTERM_REAL_USER@alibaba-inc.com
# Create Date: 2023-01-19 10:36
# Modify Author: $SHTERM_REAL_USER@alibaba-inc.com
# Modify Date: 2023-06-15 10:53
# Function: 
#***************************************************************#

if [[ -z $(rpm -qa | grep zlib-devel) ]];then yum install zlib-devel -y;fi
if [[ -z $(rpm -qa | grep ncurses-devel) ]];then yum install ncurses-devel -y;fi
if [[ -z $(rpm -qa | grep gcc) ]];then yum install gcc;fi
if [[ -z $(rpm -qa | grep make) ]];then yum install make;fi

#if [[ -z $(rpm -qa | grep kernel-devel-$(uname -r)) ]]; then yum install kernel-devel-$(uname -r) -y;fi

#if [[ -z $(lsmod | grep netatop) ]] 
#then 
#    echo "[WARN] netatop module didn't load, try to install"
#    cd netatop-3.1 && make && make install && systemctl start netatop && systemctl enable netatop && cd ..
#    echo "netatop installed!"
#fi

if [[ ! -f atop ]]
then
    echo "[WARN] atop didn't compile, try to compile"
    make -j8
fi

echo "start tracing..."

# $1: sampling interval
# $2: total number of samples
if [ -z $1 ];then
        interval=10
else
        interval=$1
fi

if [ -z $2 ];then
        samples=100
else
        samples=$2
fi

./atop -J ALL $interval $samples > `hostname`-`arch`.json.`date +"%m%d-%H%M"`
