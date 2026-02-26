"""
Test Database Connection Script
Simple script to test connection to Aiven MySQL database
"""

import os
import mysql.connector
from mysql.connector import Error

# Load configuration from secrets.toml file directly
def load_db_config():
    """Load database config from secrets.toml"""
    import toml
    
    secrets_path = os.path.join('.streamlit', 'secrets.toml')
    print(f"Loading secrets from: {os.path.abspath(secrets_path)}")
    
    if not os.path.exists(secrets_path):
        print(f"❌ Secrets file not found at {secrets_path}")
        return None
    
    secrets = toml.load(secrets_path)
    print(f"Loaded secrets successfully")
    print(f"Database host from secrets: {secrets['database']['host']}")
    
    config = {
        'host': secrets['database']['host'],
        'user': secrets['database']['user'],
        'password': secrets['database']['password'],
        'database': secrets['database']['database'],
        'port': int(secrets['database']['port']),
        'ssl_disabled': False,
        'ssl_verify_cert': False,
        'ssl_verify_identity': False
    }
    
    return config

def test_connection():
    """Test the database connection"""
    print("\n" + "="*60)
    print("TESTING DATABASE CONNECTION TO AIVEN")
    print("="*60)
    
    db_config = load_db_config()
    
    if not db_config:
        print("❌ Could not load database configuration")
        return False
    
    print(f"\nConnection Details:")
    print(f"  Host: {db_config['host']}")
    print(f"  Port: {db_config['port']}")
    print(f"  User: {db_config['user']}")
    print(f"  Database: {db_config['database']}")
    print(f"  SSL Enabled: {not db_config.get('ssl_disabled', True)}")
    
    print("\nAttempting connection...\n")
    
    try:
        connection = mysql.connector.connect(**db_config)
        
        if connection.is_connected():
            print("\n" + "="*60)
            print("✓ SUCCESS! Connected to Aiven MySQL database")
            print("="*60)
            
            # Get server info
            cursor = connection.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"\nMySQL Version: {version[0]}")
            
            # Check existing databases
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            print(f"\nAvailable databases:")
            for db in databases:
                print(f"  - {db[0]}")
            
            # Check if we can create tables (check permissions)
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"\nExisting tables in '{db_config['database']}':")
            if tables:
                for table in tables:
                    print(f"  - {table[0]}")
            else:
                print("  (No tables yet - you'll need to run the schema)")
            
            cursor.close()
            connection.close()
            
            print("\n" + "="*60)
            print("Connection test completed successfully!")
            print("="*60 + "\n")
            return True
    except Error as e:
        print("\n" + "="*60)
        print("❌ FAILED! Could not connect to database")
        print("="*60)
        print(f"\nError: {e}")
        print(f"Error Code: {e.errno if hasattr(e, 'errno') else 'N/A'}")
        print(f"SQL State: {e.sqlstate if hasattr(e, 'sqlstate') else 'N/A'}")
        print("\nPlease check:")
        print("  1. Credentials in .streamlit/secrets.toml are correct")
        print("  2. Aiven service is running")
        print("  3. Network connection is available")
        print("  4. SSL settings are properly configured\n")
        return False

if __name__ == "__main__":
    test_connection()
