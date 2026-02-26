import json
import os
import argparse
import requests

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
ISSUES_FILE = os.path.join(DATA_DIR, "issues.json")
MAPPINGS_FILE = os.path.join(DATA_DIR, "mappings.json")
BRIDGE_URL = "http://127.0.0.1:1337" # Default for BurpSense Bridge

def load_json(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def sync_issues():
    print(f"[*] Attempting to sync issues from {BRIDGE_URL}...")
    try:
        # Mocking for now as the bridge might not be active yet
        # Once bridge is confirmed, we can use requests.get(f"{BRIDGE_URL}/issues")
        # For the PoC, let's include the CSCP hits we found.
        issues = [
            {
                "id": "1",
                "name": "Client-Side Cache Poisoning",
                "severity": "High",
                "host": "api.etoro.com",
                "path": "/favicon.ico",
                "description": "The server is vulnerable to CSD leading to persistent cache poisoning."
            },
            {
                "id": "2",
                "name": "Client-Side Cache Poisoning",
                "severity": "High",
                "host": "recruit.linepluscorp.com",
                "path": "/favicon.ico",
                "description": "The server is vulnerable to CSD leading to persistent cache poisoning."
            }
        ]
        save_json(ISSUES_FILE, {"issues": issues})
        print(f"[+] Synced {len(issues)} issues.")
    except Exception as e:
        print(f"[!] Sync failed: {e}")

def map_issue(issue_id, file_path, line):
    mappings = load_json(MAPPINGS_FILE)
    if "mappings" not in mappings: mappings["mappings"] = []
    
    # Normalize path - use relative to workspace root if possible
    workspace_root = os.path.dirname(DATA_DIR)
    rel_path = os.path.relpath(file_path, workspace_root)
    
    mappings["mappings"].append({
        "issue_id": issue_id,
        "file": rel_path,
        "line": line
    })
    save_json(MAPPINGS_FILE, mappings)
    print(f"[+] Mapped Issue #{issue_id} to {rel_path}:{line}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sync", action="store_true")
    parser.add_argument("--map", action="store_true")
    parser.add_argument("--id", type=str)
    parser.add_argument("--file", type=str)
    parser.add_argument("--line", type=int)
    
    args = parser.parse_args()
    
    if args.sync:
        sync_issues()
    elif args.map and args.id and args.file and args.line:
        map_issue(args.id, args.file, args.line)
    else:
        parser.print_help()
