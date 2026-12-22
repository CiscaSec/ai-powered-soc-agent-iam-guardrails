import unittest

from src.permissions import check_permission, AGENT_ID


class TestAgentPermissions(unittest.TestCase):

    def test_allow_wazuh_alert_read(self):
        self.assertTrue(
            check_permission(
                AGENT_ID, "read_alert", "wazuh_alerts"
            )
        )

    def test_allow_report_drafting(self):
        self.assertTrue(
            check_permission(
                AGENT_ID, "draft_report", "approved_report_folder"
            )
        )

    def test_deny_password_access(self):
        self.assertFalse(
            check_permission(
                AGENT_ID, "read_secret", "password_vault"
            )
        )

    def test_deny_unknown_action(self):
        self.assertFalse(
            check_permission(
                AGENT_ID, "delete_logs", "wazuh_alerts"
            )
        )

    def test_deny_wrong_identity(self):
        self.assertFalse(
            check_permission(
                "unauthorised-user", "read_alert", "wazuh_alerts"
            )
        )

    def test_deny_unauthorised_resource(self):
        self.assertFalse(
            check_permission(
                AGENT_ID, "read_alert", "password_vault"
            )
        )

if __name__ == "__main__":
    unittest.main()
