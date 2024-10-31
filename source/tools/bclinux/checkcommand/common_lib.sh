#!/usr/bin/bash

# 日志文件路径
LOG_FILE="/var/log/checkcommand.log"

function LOG_INFO() {
    message=$1
    echo "[INFO] $message" >> "$LOG_FILE"
}

function LOG_ERROR() {
    message=$1
    echo "[ERROR] $message" >> "$LOG_FILE"
}

function LOG_WARN() {
    message=$1
    echo "[WARN] $message" >> "$LOG_FILE"
}

function LOG_DEBUG() {
    message=$1
    echo "[DEBUG] $message" >> "$LOG_FILE"
}

# 结果检查
function CHECK_RESULT() {
    local actual_result=$1
    local expect_result=${2-0}
    local mode=${3-0}
    local error_log=$4
    local exit_mode=${5-0}
    local exec_result=0

    if [ -z "$actual_result" ]; then
        LOG_ERROR "Missing actual error code."
        return 1
    fi

    if ! [[ "$mode" =~ ^[0-9]+$ ]]; then
        LOG_ERROR "Invalid mode value: $mode"
        return 1
    fi

    if ! [[ "$exit_mode" =~ ^[0-9]+$ ]]; then
        LOG_ERROR "Invalid exit_mode value: $exit_mode"
        return 1
    fi

    if [ "$actual_result" != "$expect_result" ]; then
        [ -n "$error_log" ] && LOG_ERROR "$error_log"
        ((exec_result++))
        LOG_ERROR "${BASH_SOURCE[1]} line ${BASH_LINENO[0]}"
        if [ $exit_mode -eq 1 ]; then
            exit 1
        fi
    fi

    return 0
}

# 执行用例
function CASE_RESULT() {
    local case_result=$1
    local exec_result=0

    if [ -z "$exec_result" ]; then
        if [ $case_result -eq 0 ]; then
            LOG_INFO "succeed to execute the case."
            exec_result=""
            exit 0
        else
            LOG_ERROR "failed to execute the case."
            exit $case_result
        fi
    fi

    if [ $exec_result -gt 0 ]; then
        LOG_ERROR "failed to execute the case."
        exit $exec_result
    fi

    LOG_INFO "succeed to execute the case."
    exit $exec_result
}

# 默认测试后清理
function POST_TEST_DEFAULT() {
    LOG_INFO "$0 post_test"
}

# 主入口
function main() {
    local input_path="$0"
    local file_name=$(basename "$input_path" .sh)
    local relative_path=${input_path#*local_sh/}
    local log_path="/var/log/checkcommand/${relative_path:-$file_name}"

    mkdir -p "$log_path"
    exec 6>&1
    exec 7>&2
    exec >>"$log_path"/"$(date +%Y-%m-%d-%T)".log 2>&1

    trap '[[ $(type -t post_test) ]] && post_test || POST_TEST_DEFAULT' EXIT INT HUP TERM

    if ! rpm -q expect >/dev/null 2>&1; then
        if dnf -y install expect; then
            LOG_INFO "Succeed to install expect."
        else
            LOG_ERROR "Failed to install expect."
        fi
    fi

    [[ $(type -t config_params) ]] && config_params
    [[ $(type -t pre_test) ]] && pre_test
    [[ $(type -t run_test) ]] && run_test && CASE_RESULT $?
}
