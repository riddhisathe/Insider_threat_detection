-- Simplified Database Schema (No Foreign Keys)

CREATE DATABASE IF NOT EXISTS InsiderThreatDB;
USE InsiderThreatDB;

DROP TABLE IF EXISTS device_whitelist;
DROP TABLE IF EXISTS restricted_files;
DROP TABLE IF EXISTS alert_logs;
DROP TABLE IF EXISTS task_insights;
DROP TABLE IF EXISTS user_activity;
DROP TABLE IF EXISTS organization;

CREATE TABLE organization (
    IPAddress VARCHAR(50) PRIMARY KEY,
    OrgName VARCHAR(100) NOT NULL,
    Username VARCHAR(100) NOT NULL,
    Password VARCHAR(255) NOT NULL,
    Role ENUM('Admin', 'Organization') DEFAULT 'Organization',
    Department VARCHAR(100),
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_activity (
    ActivityID INT AUTO_INCREMENT PRIMARY KEY,
    IPAddress VARCHAR(50) NOT NULL,
    Timestamp DATETIME NOT NULL,
    EventType VARCHAR(50) NOT NULL,
    ProcessName VARCHAR(255),
    FileName VARCHAR(255),
    FilePath VARCHAR(500),
    BytesTransferred BIGINT DEFAULT 0,
    DestIP VARCHAR(50),
    DestPort INT,
    Outcome VARCHAR(50),
    INDEX idx_ip_time (IPAddress, Timestamp),
    INDEX idx_event_type (EventType)
);

CREATE TABLE task_insights (
    InsightID INT AUTO_INCREMENT PRIMARY KEY,
    IPAddress VARCHAR(50) NOT NULL,
    Date DATE NOT NULL,
    TotalEvents INT DEFAULT 0,
    FileAccessCount INT DEFAULT 0,
    NetworkActivityVolume BIGINT DEFAULT 0,
    USBUsageCount INT DEFAULT 0,
    FailedLoginAttempts INT DEFAULT 0,
    OffHoursActivity INT DEFAULT 0,
    PrivilegeEscalations INT DEFAULT 0,
    DataTransferSize BIGINT DEFAULT 0,
    AnomalyScore FLOAT DEFAULT 0.0,
    RiskLevel ENUM('Low', 'Medium', 'High', 'Critical') DEFAULT 'Low',
    UNIQUE KEY unique_ip_date (IPAddress, Date),
    INDEX idx_risk (RiskLevel),
    INDEX idx_score (AnomalyScore)
);

CREATE TABLE alert_logs (
    AlertID INT AUTO_INCREMENT PRIMARY KEY,
    IPAddress VARCHAR(50) NOT NULL,
    Timestamp DATETIME NOT NULL,
    EventType VARCHAR(50) NOT NULL,
    Severity ENUM('Low', 'Medium', 'High', 'Critical') NOT NULL,
    Description TEXT NOT NULL,
    DeviceName VARCHAR(255),
    FileName VARCHAR(255),
    IsAcknowledged BOOLEAN DEFAULT FALSE,
    AcknowledgedBy VARCHAR(100),
    AcknowledgedAt DATETIME,
    AdminFeedback ENUM('Pending', 'Malicious', 'Negligent') DEFAULT 'Pending',
    INDEX idx_severity (Severity),
    INDEX idx_acknowledged (IsAcknowledged),
    INDEX idx_timestamp (Timestamp)
);

CREATE TABLE restricted_files (
    FileID INT AUTO_INCREMENT PRIMARY KEY,
    FilePath VARCHAR(500) NOT NULL UNIQUE,
    Description VARCHAR(255),
    RestrictedFor VARCHAR(100) DEFAULT 'ALL',
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE device_whitelist (
    DeviceID INT AUTO_INCREMENT PRIMARY KEY,
    IPAddress VARCHAR(50) NOT NULL,
    DeviceName VARCHAR(255) NOT NULL,
    DeviceType VARCHAR(50),
    IsAllowed BOOLEAN DEFAULT TRUE,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO organization (IPAddress, OrgName, Username, Password, Role, Department) 
VALUES ('ADMIN', 'System Admin', 'admin', 'admin123', 'Admin', 'IT');

INSERT INTO restricted_files (FilePath, Description) VALUES
('C:\\Windows\\System32\\config\\SAM', 'Windows Security Account Manager'),
('C:\\confidential\\', 'Confidential Documents Folder'),
('C:\\sensitive\\', 'Sensitive Data Folder');
