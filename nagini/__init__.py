import logging
import yaml
import re
from pythonjsonlogger.json import JsonFormatter

from nagini.config import Config, Settings



# Setup logging
handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())

logger = logging.getLogger("nagini")
logger.setLevel(logging.DEBUG)
logger.addHandler(handler)




settings = Settings()

# Parse config file
with open("./nagini/config.yaml") as f:
    raw = yaml.safe_load(f)

config = Config(**raw)
