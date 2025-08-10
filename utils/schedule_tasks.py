from apscheduler.triggers.cron import CronTrigger
from utils.config import scheduler
import zoneinfo

time_zone = zoneinfo.ZoneInfo('Asia/Jerusalem')