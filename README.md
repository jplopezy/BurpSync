# BurpSync 🛡️

**Bridging Burp Suite findings with your IDE context.**

BurpSync is a lightweight integration engine designed to map security findings from Burp Suite directly to source code lines within VS Code. It provides a visual dashboard and persistent mapping for efficient vulnerability management.

## Features
- **Live Issue Fetching**: Sync issues directly from Burp Suite (requires BurpSense Bridge).
- **Manual Mapping**: Bind Burp Issue IDs to specific files and line numbers.
- **Dynamic Dashboard**: Interactive Markdown UI with clickable links to vulnerable code.
- **Persistence**: Mappings are stored in `.burpsync/mappings.json` for team collaboration.

## Getting Started
1. **Configure Bridge**: Ensure Burp Suite has the Bridge extension running on `127.0.0.1:1337`.
2. **Sync Findings**: Run `python .burpsync/burpsync.py --sync` to fetch latest issues.
3. **Map Finding**: 
   ```bash
   python .burpsync/burpsync.py --map --id 123 --file src/app.py --line 45
   ```
4. **View Dashboard**: Open `.burpsync/dashboard.md` to see your security posture.

## License
MIT
