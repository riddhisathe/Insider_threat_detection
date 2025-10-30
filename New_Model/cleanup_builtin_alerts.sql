-- Remove alerts for built-in USB devices
DELETE FROM alert_logs WHERE 
   DeviceName LIKE '%Input Device%' 
   OR DeviceName LIKE '%Host Controller%' 
   OR DeviceName LIKE '%Root Hub%'
   OR DeviceName LIKE '%Composite%'
   OR DeviceName LIKE '%Microsoft%'
   OR DeviceName LIKE '%Intel%'
   OR DeviceName LIKE '%AMD%'
   OR DeviceName LIKE '%Realtek%'
   OR DeviceName LIKE '%Generic%'
   OR DeviceName LIKE '%Webcam%'
   OR DeviceName LIKE '%Camera%'
   OR DeviceName LIKE '%Microphone%'
   OR DeviceName LIKE '%Audio%'
   OR DeviceName LIKE '%Bluetooth%'
   OR DeviceName LIKE '%Keyboard%'
   OR DeviceName LIKE '%Mouse%';

-- Remove corresponding activity logs
DELETE FROM user_activity WHERE 
   ProcessName LIKE '%Input Device%' 
   OR ProcessName LIKE '%Host Controller%' 
   OR ProcessName LIKE '%Root Hub%'
   OR ProcessName LIKE '%Composite%'
   OR ProcessName LIKE '%Microsoft%'
   OR ProcessName LIKE '%Intel%';
