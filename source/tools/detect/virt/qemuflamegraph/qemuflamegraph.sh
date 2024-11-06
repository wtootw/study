#!/bin/sh
#****************************************************************#
# ScriptName: qemuflamegraph.sh
# Author: dinglimin@cmss.chinamobile.com
# Create Date: 2023-04-25 10:53
# Function:
#***************************************************************#
TOOLS_ROOT="$SYSAK_WORK_PATH/tools"
LOGDIR="/var/log/sysak/"
time=20
global_cpuflamegraph=${LOGDIR}global_cpuflamegraph-`date "+%Y-%m-%d-%H-%M-%S"`.svg
datafile=${LOGDIR}qemucpuflamegraph-`date "+%Y-%m-%d-%H-%M-%S"`.log

usage() {
	sudo echo "sysak qemucpuflamegraph: show qemu-kvm process consumption"
	sudo echo "options: -h,          help information"
        sudo echo "         -t, time, perf record time, default to 20 seconds"
        sudo echo "         -d <string>, domain name or uuid"
}

collect_global_framegraph() {
	if [ -f  $TOOLS_ROOT/cpu_flamegraph ]; then
		global_cpuflamegraph=${LOGDIR}global_cpuflamegraph-`date "+%Y-%m-%d-%H-%M-%S"`.svg
		$TOOLS_ROOT/cpu_flamegraph -d $time -p $1| xargs -I {} sudo cp {} $global_cpuflamegraph
	fi
}

monitor() {
        sudo rpm -qa |grep -w "^perf"
	if [ $? -ne 0 ]; then
		yum install -y perf
		sudo rpm -qa |grep -w "^perf"
		if [ $? -ne 0 ]; then
			sudo echo "can not install perf"
			exit -1
		fi
	fi

	sudo ps aux  |grep qemu |grep $domain >/dev/null 2>&1
        if [ $? -ne 0 ]; then
                sudo echo "vm can not find: $domain"
                exit -1
        fi  

	pid=`sudo ps aux  |grep qemu |grep $domain | awk '{print $2}'`
	if [[ -z "$pid" ]]; then
                sudo echo "vm can not find: $domain pid"
		exit -1
	fi

	collect_global_framegraph $pid
        datafile=${LOGDIR}qemucpuflamegraph-`date "+%Y-%m-%d-%H-%M-%S"`.log
	sudo echo "####################################################################################" > $datafile

	sudo echo "Time: `date "+%Y-%m-%d %H:%M:%S"`" >> $datafile
	if [ -e $global_cpuflamegraph ];then
		sudo echo "$global_cpuflamegraph" >> $datafile
	else
		sudo echo "Failed to generate cpu flamwgrapg" >> $datafile
	fi

	sudo echo "####################################################################################" >> $datafile
	sudo cat ${global_cpuflamegraph} >> $datafile

}

mk_log_dir() {
	if [ ! -d "$LOGDIR" ];then
		sudo mkdir -p $LOGDIR
	fi
}

while getopts 't:d:h' OPT; do
	case $OPT in
		"h")
			usage
			exit 0
			;;
		"t")
			time="$OPTARG"
			;;
		"d")
			domain="$OPTARG"
			;;
		*)
			usage
			exit -1
		;;
	esac
done

mk_log_dir

monitor
