
import json
from collections import deque

from src.permissions import check_permission, AGENT_ID

alert_file = "/var/ossec/logs/alerts/alerts.json"

# Check IAM permission before accessing Wazuh alerts
if not check_permission(AGENT_ID, "read_alert", "wazuh_alerts"):
    print("ACCESS DENIED: Agent cannot read Wazuh alerts.")
    exit()

print("ACCESS GRANTED: Agent can read Wazuh alerts.")

# Read the last five alerts
with open(alert_file, "r") as file:
    alerts = deque(file, maxlen=5)

print("\nWAZUH SECURITY ALERTS")
print("=" * 40)

for alert in alerts:
    data = json.loads(alert)
    rule = data.get("rule", {})

    print("Timestamp:", data.get("timestamp"))
    print("Severity:", rule.get("level"))
    print("Rule ID:", rule.get("id"))
    print("Description:", rule.get("description"))
    print("-" * 40)
