import sqlite3
import os

def check_db():
    db_path = "projects.db"
    print(f"Checking database at: {os.path.abspath(db_path)}")
    
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        
        # Check tables
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cur.fetchall()
        print(f"\nTables found: {tables}")
        
        # Check projects table structure
        cur.execute("PRAGMA table_info(projects)")
        columns = cur.fetchall()
        print(f"\nTable structure:")
        for col in columns:
            print(f"- {col}")
        
        # Check content
        cur.execute("SELECT COUNT(*) FROM projects")
        count = cur.fetchone()[0]
        print(f"\nNumber of projects: {count}")
        
        if count > 0:
            cur.execute("SELECT * FROM projects LIMIT 1")
            sample = cur.fetchone()
            print(f"Sample project: {sample}")
            
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    check_db()