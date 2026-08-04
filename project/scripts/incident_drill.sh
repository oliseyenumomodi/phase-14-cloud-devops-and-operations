#!/usr/bin/env bash
set -euo pipefail

echo "Phase 14 incident drill"
echo "1. Record current image digest and service health."
echo "2. Stop the API service to trigger availability alert."
echo "3. Confirm alert, owner and runbook link."
echo "4. Restore the API and verify readiness."
echo "5. Deploy an intentionally invalid candidate in the sandbox."
echo "6. Confirm the health gate initiates rollback."
echo "7. Verify metrics, logs and request IDs."
echo "8. Restore a current backup into the test database."
echo "9. Complete the incident record and follow-up actions."
