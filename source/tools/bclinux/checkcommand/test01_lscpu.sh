#!/usr/bin/bash

# 创建日期: 2024-10-15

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
    lscpu &>/dev/null
    CHECK_RESULT $? 0 0 "lscpu 命令执行失败"
    if [ $? -eq 0 ]; then
        lscpu_passed=true
    fi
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
