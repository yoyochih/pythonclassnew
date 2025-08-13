print("""# Packaging (on macOS/Linux)
pip install pyinstaller
pyinstaller --onefile your_app.py

# On macOS app bundle:
pyinstaller --windowed --name YourApp your_app.py
""")