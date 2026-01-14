import os
import time
import logging
from datetime import datetime
from croniter import croniter
from feishu_demo import send_feishu_msg

# ===== logging =====
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    filename=LOG_FILE,
    filemode="a",
)

logger = logging.getLogger(__name__)

# ===== cron =====
cron_expr = "55 20 * * 1-5"

while True:
    now = datetime.now()
    next_time = croniter(cron_expr, now).get_next(datetime)

    logger.info("下一次执行时间: %s", next_time)

    wait_time = (next_time - now).total_seconds()
    if wait_time <= 0:
        time.sleep(1)
        continue

    # 分段 sleep，避免长时间阻塞
    while wait_time > 0:
        sleep_sec = min(wait_time, 60)
        time.sleep(sleep_sec)
        wait_time -= sleep_sec

    try:
        send_feishu_msg()
        logger.info("飞书消息发送成功")
    except Exception:
        logger.exception("飞书消息发送失败")