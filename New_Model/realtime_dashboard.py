"""Real-time Insider Threat Detection Dashboard with Flask-SocketIO"""
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_socketio import SocketIO, emit
import mysql.connector
from datetime import datetime, timedelta
import json

app = Flask(__name__)
app.secret_key = 'insider_threat_secret_key_2025'
socketio = SocketIO(app, cors_allowed_origins="*")

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Set via config or env
    'database': 'InsiderThreatDB'
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# Authentication
@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM organization WHERE Username=%s AND Password=%s", 
                      (username, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if user:
            session['user'] = user['Username']
            session['role'] = user['Role']
            session['ip'] = user['IPAddress']
            return redirect(url_for('dashboard'))
        return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    # Get statistics
    if session['role'] == 'Admin':
        cursor.execute("SELECT COUNT(DISTINCT IPAddress) as total FROM organization WHERE IPAddress != 'ADMIN'")
        active_users = cursor.fetchone()['total']
        
        cursor.execute("SELECT COUNT(*) as total FROM alert_logs WHERE IsAcknowledged=0")
        pending_alerts = cursor.fetchone()['total']
        
        cursor.execute("SELECT COUNT(*) as total FROM alert_logs WHERE Severity='Critical' AND DATE(Timestamp)=CURDATE()")
        critical_today = cursor.fetchone()['total']
    else:
        cursor.execute("SELECT COUNT(*) as total FROM alert_logs WHERE IPAddress=%s AND IsAcknowledged=0", 
                      (session['ip'],))
        pending_alerts = cursor.fetchone()['total']
        active_users = 1
        critical_today = 0
    
    cursor.close()
    conn.close()
    
    return render_template('realtime_dashboard.html', 
                         active_users=active_users,
                         pending_alerts=pending_alerts,
                         critical_today=critical_today)

# REST APIs
@app.route('/api/log_event', methods=['POST'])
def log_event():
    """Log a new system event"""
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    
    query = """INSERT INTO user_activity 
               (IPAddress, Timestamp, EventType, ProcessName, FileName, FilePath, 
                BytesTransferred, DestIP, DestPort, Outcome)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
    
    values = (
        data.get('ip'), datetime.now(), data.get('event_type'),
        data.get('process_name'), data.get('file_name'), data.get('file_path'),
        data.get('bytes_transferred', 0), data.get('dest_ip'), 
        data.get('dest_port'), data.get('outcome', 'success')
    )
    
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({'status': 'success', 'message': 'Event logged'})

@app.route('/api/get_alerts')
def get_alerts():
    """Fetch alerts for dashboard"""
    limit = request.args.get('limit', 50, type=int)
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    if session.get('role') == 'Admin':
        cursor.execute(f"""SELECT a.*, COALESCE(o.OrgName, 'Unknown') as OrgName, 
                         COALESCE(o.Department, 'N/A') as Department 
                         FROM alert_logs a 
                         LEFT JOIN organization o ON a.IPAddress = o.IPAddress 
                         ORDER BY a.Timestamp DESC LIMIT {limit}""")
    else:
        cursor.execute(f"""SELECT * FROM alert_logs 
                         WHERE IPAddress=%s 
                         ORDER BY Timestamp DESC LIMIT {limit}""", 
                      (session.get('ip'),))
    
    alerts = cursor.fetchall()
    cursor.close()
    conn.close()
    
    # Convert datetime to string
    for alert in alerts:
        if alert.get('Timestamp'):
            alert['Timestamp'] = alert['Timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        if alert.get('AcknowledgedAt'):
            alert['AcknowledgedAt'] = alert['AcknowledgedAt'].strftime('%Y-%m-%d %H:%M:%S')
    
    return jsonify(alerts)

@app.route('/api/trigger_alert', methods=['POST'])
def trigger_alert():
    """Trigger real-time alert notification"""
    data = request.json
    alert_id = data.get('alert_id')
    
    # Fetch alert details
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM alert_logs WHERE AlertID=%s", (alert_id,))
    alert = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if alert:
        alert['Timestamp'] = alert['Timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        # Broadcast to all connected clients
        socketio.emit('new_alert', alert)
        return jsonify({'status': 'success', 'message': 'Alert broadcasted'})
    
    return jsonify({'status': 'error', 'message': 'Alert not found'}), 404

@app.route('/api/acknowledge_alert', methods=['POST'])
def acknowledge_alert():
    """Acknowledge an alert"""
    data = request.json
    alert_id = data.get('alert_id')
    feedback = data.get('feedback', 'Pending')
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""UPDATE alert_logs 
                     SET IsAcknowledged=1, AcknowledgedBy=%s, 
                         AcknowledgedAt=%s, AdminFeedback=%s 
                     WHERE AlertID=%s""",
                  (session.get('user'), datetime.now(), feedback, alert_id))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({'status': 'success', 'message': 'Alert acknowledged'})

@app.route('/api/get_statistics')
def get_statistics():
    """Get dashboard statistics"""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    
    # Alert severity distribution
    cursor.execute("""SELECT Severity, COUNT(*) as count 
                     FROM alert_logs 
                     WHERE DATE(Timestamp) >= DATE_SUB(CURDATE(), INTERVAL 7 DAYS)
                     GROUP BY Severity""")
    severity_dist = cursor.fetchall()
    
    # Daily alert trend
    cursor.execute("""SELECT DATE(Timestamp) as date, COUNT(*) as count 
                     FROM alert_logs 
                     WHERE DATE(Timestamp) >= DATE_SUB(CURDATE(), INTERVAL 7 DAYS)
                     GROUP BY DATE(Timestamp) 
                     ORDER BY date""")
    daily_trend = cursor.fetchall()
    
    # Top event types
    cursor.execute("""SELECT EventType, COUNT(*) as count 
                     FROM alert_logs 
                     WHERE DATE(Timestamp) >= DATE_SUB(CURDATE(), INTERVAL 7 DAYS)
                     GROUP BY EventType 
                     ORDER BY count DESC LIMIT 5""")
    top_events = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    # Convert dates to strings
    for item in daily_trend:
        item['date'] = item['date'].strftime('%Y-%m-%d')
    
    return jsonify({
        'severity_distribution': severity_dist,
        'daily_trend': daily_trend,
        'top_events': top_events
    })

@app.route('/api/get_user_activity')
def get_user_activity():
    """Get user activity logs"""
    ip = request.args.get('ip', session.get('ip'))
    
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""SELECT * FROM user_activity 
                     WHERE IPAddress=%s 
                     ORDER BY Timestamp DESC LIMIT 100""", (ip,))
    activities = cursor.fetchall()
    cursor.close()
    conn.close()
    
    for activity in activities:
        activity['Timestamp'] = activity['Timestamp'].strftime('%Y-%m-%d %H:%M:%S')
    
    return jsonify(activities)

# WebSocket events
@socketio.on('connect')
def handle_connect():
    print(f"Client connected: {request.sid}")
    emit('connection_response', {'status': 'connected'})

@socketio.on('disconnect')
def handle_disconnect():
    print(f"Client disconnected: {request.sid}")

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        DB_CONFIG['password'] = sys.argv[1]
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
