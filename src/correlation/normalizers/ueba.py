from datetime import datetime
from typing import Dict
from ..event_schema import UnifiedEvent
from ..event_validator import validate_event


def normalize_ueba_alert(row: Dict) -> UnifiedEvent:
    event: UnifiedEvent = {
        "event_id": f"UEBA-{row.get('user')}",
        "timestamp": datetime.utcnow().isoformat(),

        "source": "ueba",
        "entity_type": "user",
        "entity_id": row["user"],

        "event_type": "behavior_anomaly",
        "severity": 7,
        "confidence": 0.85,

        "raw_score": row["risk_score"],
        "normalized_score": min(row["risk_score"], 100),

        "metadata": {
            "login_count": row.get("login_count"),
            "command_count": row.get("command_count")
        }
    }

    validate_event(event)
    return event
