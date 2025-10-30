-- Delete all unacknowledged (pending) alerts
DELETE FROM alert_logs WHERE IsAcknowledged = 0;
