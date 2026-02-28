import sqlite3

conn = sqlite3.connect('service_finder.db')
c = conn.cursor()

# Show current services
print("Before fix:")
for row in c.execute('SELECT u.name, w.service FROM workers w JOIN users u ON w.user_id = u.id'):
    print(row)

# Fix compound service keys - extract the last part after the last underscore
rows = c.execute('SELECT id, service FROM workers').fetchall()
for worker_id, service in rows:
    # If service has underscores with emoji prefix, extract plain name
    parts = service.split('_')
    # Take the last non-empty part
    plain_service = parts[-1].strip() if parts else service
    if plain_service != service and plain_service:
        print(f"Fixing '{service}' -> '{plain_service}'")
        c.execute('UPDATE workers SET service = ? WHERE id = ?', (plain_service, worker_id))

conn.commit()

print("\nAfter fix:")
for row in c.execute('SELECT u.name, w.service FROM workers w JOIN users u ON w.user_id = u.id'):
    print(row)

conn.close()
print("Done!")
