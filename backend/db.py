import csv
import sqlite3

conn = sqlite3.connect("jarvis.db")
cursor = conn.cursor()

# Create tables if not exists
cursor.execute("CREATE TABLE IF NOT EXISTS sys_command(id INTEGER PRIMARY KEY, name VARCHAR(100), path VARCHAR(1000))")
cursor.execute("CREATE TABLE IF NOT EXISTS web_command(id INTEGER PRIMARY KEY, name VARCHAR(100), url VARCHAR(1000))")

# --------- Local Apps (Windows Default + Popular) ----------
# sys_apps = [
#     ('notepad', r'C:\Windows\System32\notepad.exe'),
#     ('calculator', r'C:\Windows\System32\calc.exe'),
#     ('paint', r'C:\Windows\System32\mspaint.exe'),
#     ('wordpad', r'C:\Windows\System32\write.exe'),
#     ('cmd', r'C:\Windows\System32\cmd.exe'),
#     ('powershell', r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe'),
#     ('edge', r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'),
#     ('chrome', r'C:\Program Files\Google\Chrome\Application\chrome.exe'),
#     ('firefox', r'C:\Program Files\Mozilla Firefox\firefox.exe'),
#     ('vlc', r'C:\Program Files\VideoLAN\VLC\vlc.exe'),
#     ('obs', r'C:\Program Files\obs-studio\bin\64bit\obs64.exe'),
#     ('spotify', r'C:\Users\\YourUser\\AppData\\Roaming\\Spotify\\Spotify.exe'),
#     ('discord', r'C:\Users\\YourUser\\AppData\\Local\\Discord\\Update.exe --processStart Discord.exe'),
#     ('whatsapp', r'C:\Users\\YourUser\\AppData\\Local\\WhatsApp\\WhatsApp.exe'),
#     ('steam', r'C:\Program Files (x86)\\Steam\\steam.exe'),
#     ('vscode', r'C:\Users\tech\AppData\Local\Programs\Microsoft VS Code\Code.exe'),

#     ('zoom', r'C:\Users\\YourUser\\AppData\\Roaming\\Zoom\\bin\\Zoom.exe'),
# ]

# # --------- Websites ----------
# websites = [
#     ('google', 'https://www.google.com'),
#     ('youtube', 'https://www.youtube.com'),
#     ('gmail', 'https://mail.google.com'),
#     ('github', 'https://github.com'),
#     ('chatgpt', 'https://chat.openai.com'),
#     ('huggingface', 'https://huggingface.co'),
#     ('stackoverflow', 'https://stackoverflow.com'),
#     ('linkedin', 'https://www.linkedin.com'),
#     ('twitter', 'https://twitter.com'),
#     ('instagram', 'https://www.instagram.com'),
#     ('facebook', 'https://www.facebook.com'),
#     ('amazon', 'https://www.amazon.in'),
#     ('flipkart', 'https://www.flipkart.com'),
#     ('netflix', 'https://www.netflix.com'),
#     ('spotify', 'https://open.spotify.com'),
# ]

# Insert into sys_command
# for name, path in sys_apps:
#     cursor.execute("INSERT OR IGNORE INTO sys_command (name, path) VALUES (?, ?)", (name, path))

# # Insert into web_command
# for name, url in websites:
#     cursor.execute("INSERT OR IGNORE INTO web_command (name, url) VALUES (?, ?)", (name, url))

conn.commit()
conn.close()

# print("✅ Default apps & websites added successfully!")
