#!/bin/bash

SCRIPTS_PATH="/usr/local/sysak/.sysak_components/tools/syscommand_check_scripts"

function run_tests() {
    test_scripts=($(ls test*.sh 2>/dev/null))

    if [ ${#test_scripts[@]} -eq 0 ]; then
        log_error "No test scripts found in the current directory."
        echo "No test scripts found in the current directory."
        exit 1
    fi

    for script in "${test_scripts[@]}"; do
        result=$(bash "$script")
        exit_code=$?

        if [ $exit_code -eq 0 ]; then
            echo "The result of running the $script script is $exit_code"
        else
            echo "The result of running the $script script is $exit_code"
        fi
    done
}

function print_help() {
    echo "Usage: sysak syscommand_check [options]"
    echo ""
    echo "Options:"
    echo "  clear       Run the clear.sh script in the current directory"
    echo "  --help, -h  Show this help message and exit"
    echo ""
    echo "Examples:"
    echo "  sysak syscommand_check        Perform the default operation (copy files)"
    echo "  sysak syscommand_check clear  Run the clear.sh script"
}

function check_parameter (){
    if [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
	print_help
	exit 0
    fi

    if [ "$1" = "clear" ]; then
        if [ -f "./clear.sh" ]; then
            sh clear.sh
        else
            echo "Error: clear.sh not found in the current directory."
            exit 1
        fi
    fi
}

# 主函数入口
main() {
    check_parameter "$1" 
    cd  $SCRIPTS_PATH  || { echo "Error: Failed to change directory to $SCRIPTS_PATH"; exit 1; }
    if [ ! -f "$SCRIPTS_PATH/common_lib.sh" ]; then
        echo "Error: $SCRIPTS_PATH/common_lib.sh not found."
        exit 1
    fi

    source "$SCRIPTS_PATH/common_lib.sh"
    run_tests
}

# 脚本入口
main "$@"
