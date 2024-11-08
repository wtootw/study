#!/bin/bash

# uname - 用于显示系统的内核和其他相关信息。用于了解当前系统的基本信息，包括操作系统、内核版本、主机名等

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
    uname_passed=false

    # 检查 uname 命令
    uname_output=$(uname -a)
    uname_result=$?

    if [ $uname_result -eq 0 ]; then
        uname_passed=true
        #log_info "uname 命令: 通过"
        log_info "uname 命令输出: $uname_output"
    else
        log_error "uname 命令: 失败"
        log_error "uname 命令输出: $uname_output"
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
    if [ "$uname_passed" = true ]; then
        return 0
    else
        return 1
    fi
}

# 脚本入口
main "$@"
