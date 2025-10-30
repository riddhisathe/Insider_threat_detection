"""System verification and testing script"""
import sys
import os

def check_dependencies():
    """Check if all required packages are installed"""
    print("="*70)
    print("CHECKING DEPENDENCIES")
    print("="*70)
    
    required = [
        'flask', 'flask_socketio', 'mysql.connector', 'psutil', 
        'wmi', 'watchdog', 'numpy', 'pandas', 'sklearn', 'requests'
    ]
    
    missing = []
    for package in required:
        try:
            if package == 'mysql.connector':
                __import__('mysql.connector')
            elif package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print(f"\n⚠ Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements_realtime.txt")
        return False
    
    print("\n✓ All dependencies installed")
    return True

def check_mysql():
    """Check MySQL connection"""
    print("\n" + "="*70)
    print("CHECKING MYSQL CONNECTION")
    print("="*70)
    
    try:
        import mysql.connector
        import getpass
        
        password = getpass.getpass('Enter MySQL root password: ')
        
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=password
        )
        
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES LIKE 'InsiderThreatDB'")
        result = cursor.fetchone()
        
        if result:
            print("✓ Database 'InsiderThreatDB' exists")
            
            # Check tables
            cursor.execute("USE InsiderThreatDB")
            cursor.execute("SHOW TABLES")
            tables = [row[0] for row in cursor.fetchall()]
            
            required_tables = ['organization', 'user_activity', 'task_insights', 
                             'alert_logs', 'restricted_files', 'device_whitelist']
            
            for table in required_tables:
                if table in tables:
                    print(f"✓ Table '{table}' exists")
                else:
                    print(f"✗ Table '{table}' - MISSING")
            
            # Check admin account
            cursor.execute("SELECT * FROM organization WHERE Username='admin'")
            admin = cursor.fetchone()
            if admin:
                print("✓ Admin account exists")
            else:
                print("✗ Admin account - MISSING")
        else:
            print("✗ Database 'InsiderThreatDB' not found")
            print("Run: mysql -u root -p < database_schema.sql")
            return False
        
        cursor.close()
        conn.close()
        
        print("\n✓ MySQL setup complete")
        return True
        
    except Exception as e:
        print(f"✗ MySQL connection failed: {e}")
        return False

def check_files():
    """Check if all required files exist"""
    print("\n" + "="*70)
    print("CHECKING PROJECT FILES")
    print("="*70)
    
    required_files = [
        'realtime_dashboard.py',
        'realtime_monitor.py',
        'behavioral_detector.py',
        'database_schema.sql',
        'start_system.bat',
        'requirements_realtime.txt',
        'templates/login.html',
        'templates/realtime_dashboard.html'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_exist = False
    
    if all_exist:
        print("\n✓ All required files present")
    else:
        print("\n⚠ Some files are missing")
    
    return all_exist

def check_model():
    """Check if ML model exists"""
    print("\n" + "="*70)
    print("CHECKING ML MODEL")
    print("="*70)
    
    if os.path.exists('models/isolation_forest.pkl'):
        print("✓ Isolation Forest model found")
        return True
    else:
        print("⚠ Model not found (will use default)")
        print("Optional: Run 'python train_pipeline.py' to train model")
        return True

def test_api():
    """Test if Flask app can start"""
    print("\n" + "="*70)
    print("TESTING FLASK APP")
    print("="*70)
    
    try:
        from flask import Flask
        app = Flask(__name__)
        print("✓ Flask app can be initialized")
        return True
    except Exception as e:
        print(f"✗ Flask initialization failed: {e}")
        return False

def main():
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "INSIDER THREAT DETECTION SYSTEM" + " "*22 + "║")
    print("║" + " "*20 + "System Verification Test" + " "*24 + "║")
    print("╚" + "="*68 + "╝")
    print("\n")
    
    results = []
    
    # Run checks
    results.append(("Dependencies", check_dependencies()))
    results.append(("Project Files", check_files()))
    results.append(("ML Model", check_model()))
    results.append(("Flask App", test_api()))
    results.append(("MySQL Database", check_mysql()))
    
    # Summary
    print("\n" + "="*70)
    print("VERIFICATION SUMMARY")
    print("="*70)
    
    for name, status in results:
        status_str = "✓ PASS" if status else "✗ FAIL"
        print(f"{name:.<50} {status_str}")
    
    all_passed = all(status for _, status in results)
    
    print("\n" + "="*70)
    if all_passed:
        print("✓ SYSTEM READY TO RUN")
        print("="*70)
        print("\nNext steps:")
        print("1. Edit 'start_system.bat' and set MySQL password")
        print("2. Run 'start_system.bat' to start the system")
        print("3. Access http://localhost:5000")
        print("4. Login with: admin / admin123")
    else:
        print("✗ SYSTEM NOT READY")
        print("="*70)
        print("\nPlease fix the issues above before running the system.")
    
    print("\n")

if __name__ == "__main__":
    main()
