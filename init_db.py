# One-time initializer to create the projects.db file and table.
import DAL

if __name__ == "__main__":
    DAL.init_db()
    print("projects.db initialized (or already existed).")
