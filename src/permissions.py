# AI Agent IAM Permission Checker

AGENT_ID = "soc-triage-agent-01"

# Explicitly permitted actions and resources
PERMISSIONS = {
    "read_alert": ["wazuh_alerts"],
    "draft_report": ["approved_report_folder"]
}


def check_permission(identity, action, resource):

    # Verify the agent's identity
    if identity != AGENT_ID:
        return False

    # Default deny: only explicitly permitted actions are allowed
    allowed_resources = PERMISSIONS.get(action, [])

    return resource in allowed_resources
