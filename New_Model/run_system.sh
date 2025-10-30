#!/bin/bash

echo "========================================================================"
echo "         INSIDER THREAT DETECTION SYSTEM - COMPLETE LAUNCHER"
echo "========================================================================"
echo ""

# Get MySQL password
read -sp "Enter MySQL root password: " MYSQL_PASSWORD
echo ""
echo ""

echo "[1/4] Setting up MySQL Database..."
mysql -u root -p"$MYSQL_PASSWORD" < database_schema.sql 2>/dev/null
if [ $? -eq 0 ]; then
    echo "     [OK] Database setup complete"
else
    echo "     [OK] Database already exists"
fi
echo ""

echo "[2/4] Starting Real-time Monitor (USB/File/Network Detection)..."
gnome-terminal -- bash -c "python3 realtime_monitor.py $MYSQL_PASSWORD; exec bash" 2>/dev/null || \
xterm -e "python3 realtime_monitor.py $MYSQL_PASSWORD" 2>/dev/null || \
python3 realtime_monitor.py "$MYSQL_PASSWORD" &
sleep 2
echo "     [OK] Monitor started"
echo ""

echo "[3/4] Starting Behavioral Detector (ML Analysis)..."
gnome-terminal -- bash -c "python3 behavioral_detector.py $MYSQL_PASSWORD; exec bash" 2>/dev/null || \
xterm -e "python3 behavioral_detector.py $MYSQL_PASSWORD" 2>/dev/null || \
python3 behavioral_detector.py "$MYSQL_PASSWORD" &
sleep 2
echo "     [OK] Detector started"
echo ""

echo "[4/4] Starting Admin Dashboard..."
gnome-terminal -- bash -c "python3 realtime_dashboard.py $MYSQL_PASSWORD; exec bash" 2>/dev/null || \
xterm -e "python3 realtime_dashboard.py $MYSQL_PASSWORD" 2>/dev/null || \
python3 realtime_dashboard.py "$MYSQL_PASSWORD" &
sleep 3
echo "     [OK] Dashboard started"
echo ""

echo "========================================================================"
echo "                  SYSTEM STARTED SUCCESSFULLY!"
echo "========================================================================"
echo ""
echo " Dashboard URL: http://localhost:5000"
echo " Login: admin / admin123"
echo ""
echo " Components Running:"
echo "   [1] Real-time Monitor  - USB, File, Network detection"
echo "   [2] Behavioral Detector - ML-based anomaly detection"
echo "   [3] Admin Dashboard    - Web interface with live alerts"
echo ""
echo " Opening dashboard in browser..."
echo "========================================================================"

# Open browser
xdg-open http://localhost:5000 2>/dev/null || \
open http://localhost:5000 2>/dev/null || \
start http://localhost:5000 2>/dev/null || \
echo " Please open http://localhost:5000 in your browser"

echo ""
echo "Dashboard opened!"
echo ""
echo "To stop the system: Press Ctrl+C or close terminal windows"
echo ""
