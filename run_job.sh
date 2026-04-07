#!/bin/bash

LOG_FILE="/var/log/myjob.log"
MAX_SIZE=5242880  # 5MB 的字节数

# 1. 执行 Python 脚本，并在每一行输出前加上时间戳
/root/msg-sender/venv/bin/python /root/msg-sender/feishu_demo.py 2>&1 | while read line; do
    echo "$(date '+%Y-%m-%d %H:%M:%S') $line" >> $LOG_FILE
done

# 2. 检查日志大小，如果超过 5MB，就清理掉旧的内容（保留最后 1000 行）
FILE_SIZE=$(stat -c%s "$LOG_FILE")
if [ $FILE_SIZE -gt $MAX_SIZE ]; then
    tail -n 1000 "$LOG_FILE" > "$LOG_FILE.tmp" && mv "$LOG_FILE.tmp" "$LOG_FILE"
fi