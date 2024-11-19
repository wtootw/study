#!/bin/bash

LOG_FILE="/var/log/syscommand_check.log"

if [ -f "$LOG_FILE" ]; then
        if rm -f "$LOG_FILE"; then
            echo "File $LOG_FILE has been successfully deleted."
        else
            echo "Failed to delete file $LOG_FILE."
        fi
else
    echo "File $LOG_FILE does not exist."
fi
