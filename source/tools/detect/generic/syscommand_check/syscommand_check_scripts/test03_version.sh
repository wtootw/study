#!/bin/bash
# 获取操作系统版本信息：/etc/os-release， /etc/redhat-release， /etc/debian_version

# 获取脚本所在目录
OET_PATH=$(cd "$(dirname "$0")" || exit 1; pwd)
source "$OET_PATH/common_lib.sh"

# 环境准备
function pre_test() {
    OLD_LANG=$LANG
    export LANG=en_US.UTF-8
}

# 获取系统版本信息
function get_system_version() {
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        system_version="$NAME $VERSION"
    elif [ -f /etc/redhat-release ]; then
        system_version=$(cat /etc/redhat-release)
    elif [ -f /etc/debian_version ]; then
        system_version="Debian $(cat /etc/debian_version)"
    else
        system_version="Unknown"
    fi

    echo "$system_version"
}

# 测试执行
function run_test() {
    # 获取系统版本信息
    system_version=$(get_system_version)
    log_info "当前系统版本: $system_version"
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
    return 0
}

# 脚本入口
main "$@"
