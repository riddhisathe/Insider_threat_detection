-- Clear all old alerts and activity logs
DELETE FROM alert_logs;
DELETE FROM user_activity;
ALTER TABLE alert_logs AUTO_INCREMENT = 1;
ALTER TABLE user_activity AUTO_INCREMENT = 1;
