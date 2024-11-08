#!/bin/bash

# 日志级别定义
LOG_INFO="[INFO]"
LOG_ERROR="[ERROR]"

# 日志文件路径
LOG_FILE="/var/log/syscommand_check.log"

# 记录信息日志
function log_info() {
    local timestamp=$(date "+%Y-%m-%d %H:%M:%S")
    echo "${timestamp} ${LOG_INFO} $*" >> "${LOG_FILE}"
}

# 记录错误日志
function log_error() {
    local timestamp=$(date "+%Y-%m-%d %H:%M:%S")
    echo "${timestamp} ${LOG_ERROR} $*" >> "${LOG_FILE}"
}
