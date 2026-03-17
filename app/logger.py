from elasticsearch import Elasticsearch
from datetime import datetime
import os



elastic_url = os.getenv("ELASTIC_URL")
es = Elasticsearch(elastic_url)


def log_event(level, message, extra_info=None):
    """
    Sends a structured log to Elasticsearch or falls back to console on failure.
    """

    # 1. Structure the mandatory fields
    document = {
        "timestamp": datetime.utcnow().isoformat(),
        "level": level.upper(),  # Ensuring levels are always uppercase for consistency
        "message": message
    }

    # 2. Integrate extra metadata if provided
    if extra_info:
        document.update(extra_info)

    try:
        # 3. Ship to Elasticsearch index 'intel-logs'
        es.index(index="intel-logs", document=document)
    except Exception as e:
        # 4. Fallback mechanism: Print to terminal if the connection fails
        print(f"⚠️  [LOCAL LOG - {level.upper()}] {message} | Connection Error: {e}")