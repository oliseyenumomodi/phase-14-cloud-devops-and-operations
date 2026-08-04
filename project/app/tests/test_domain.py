import unittest
from domain import DependencyState, backup_is_acceptable, readiness, release_is_healthy

class OperationsDomainTests(unittest.TestCase):
    def test_readiness_reports_dependencies(self):
        ok, failures = readiness(DependencyState(database=False, migrations_current=True))
        self.assertFalse(ok)
        self.assertEqual(failures, ("database",))

    def test_release_health_gate(self):
        self.assertTrue(release_is_healthy(True, True, 0.01))
        self.assertFalse(release_is_healthy(True, True, 0.10))
        self.assertFalse(release_is_healthy(False, True, 0.0))

    def test_invalid_error_rate(self):
        with self.assertRaises(ValueError):
            release_is_healthy(True, True, 1.5)

    def test_backup_requires_restore_verification(self):
        self.assertTrue(backup_is_acceptable(4, True, 24))
        self.assertFalse(backup_is_acceptable(4, False, 24))
        self.assertFalse(backup_is_acceptable(30, True, 24))

if __name__ == "__main__":
    unittest.main()
