#!/usr/bin/bash

# 创建日期: 2024-10-15

# 获取脚本所在目录
OET_PATH=$(cd "$(dirname "$0")" || exit 1; pwd)
source "$OET_PATH/common_lib.sh"

# 日志文件路径
LOG_FILE="/var/log/checkcommand.log"

# 重定向输出到日志文件
exec 6>&1
exec 7>&2
exec 1>>"$LOG_FILE"
exec 2>>"$LOG_FILE"

# 定义要执行的测试脚本列表
TEST_SCRIPTS=("test01_lscpu.sh" "test02_uname.sh")

# 记录总测试结果
total_result=0

# 执行单个测试脚本的函数
function run_single_test() {
    local script=$1
    local script_path="$OET_PATH/$script"
    
    #LOG_INFO "开始执行测试脚本: $script_path"
    
    # 源入测试脚本并调用 main 函数
    source "$script_path" && main "$@"
    
    # 检查测试脚本的执行结果
    local result=$?
    if [ $result -ne 0 ]; then
        LOG_ERROR "The result of running the $script_path script is $result"
        total_result=$((total_result + 1))
    else
        LOG_INFO "The result of running the $script_path script is 0"
    fi
}

# 主函数，执行所有测试脚本
function main() {
    #LOG_INFO "开始执行所有测试脚本..."
    
    for script in "${TEST_SCRIPTS[@]}"; do
        run_single_test "$script"
    done
    
    # 恢复标准输出和标准错误
    exec 1>&6
    exec 2>&7
    exec 6>&-
    exec 7>&-
    
    # 检查总测试结果
    if [ $total_result -eq 0 ]; then
        echo "所有测试脚本均已执行，查看日志详情/var/log/checkcommand.log"
    else
        echo "有 $total_result 个测试脚本执行失败"
    fi
    
    #LOG_INFO "所有测试脚本执行完毕"
}

# 脚本入口
main "$@"
