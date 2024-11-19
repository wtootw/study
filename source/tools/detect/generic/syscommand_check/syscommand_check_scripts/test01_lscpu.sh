#!/bin/bash

# lscpu - lscpu 是一个非常有用的命令，用于显示有关系统 CPU 架构的详细信息

# 获取脚本所在目录
OET_PATH=$(cd "$(dirname "$0")" || exit 1; pwd)
source "$OET_PATH/common_lib.sh"

# 环境准备
function pre_test() {
    OLD_LANG=$LANG
    export LANG=en_US.UTF-8
}

# 测试执行
function run_test() {
    # 初始化测试结果变量
    lscpu_passed=false

    # 检查 lscpu 命令
    lscpu_output=$(lscpu | grep -i 'model name' | awk -F':' '{print $2}' | xargs)
    lscpu_result=$?

    if [ $lscpu_result -eq 0 ]; then
        lscpu_passed=true
        #log_info "lscpu 命令: 通过"
        log_info "lscpu 命令输出: $lscpu_output"
    else
        log_error "lscpu 命令: 失败"
        log_error "lscpu 命令输出: $lscpu_output"
    fi

    #log_info "完成测试!"
}

# 环境清理
function post_test() {
    export LANG=${OLD_LANG}
}

# 用例调用入口
function main() {
    pre_test
    run_test
    post_test

    # 返回测试结果
    if [ "$lscpu_passed" = true ]; then
        return 0
    else
        return 1
    fi
}

# 脚本入口
main "$@"
