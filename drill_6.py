import json


def load_server_config(filename):
    print(f"Attempting to load {filename}...")

    try:
        with open(filename, 'r') as file:
            config = json.load(file)
            print("SUCCESS: Configuration loaded successfully.")
            return config

    except FileNotFoundError:
        print("WARNING: Target file not found.")
        print("ACTION: Generating default safe-mode configuration.")
        return {"server_name": "fallback-node", "max-players": 10}

    except json.JSONDecodeError:
        print("CRITICAL: The JSON file is corrupted or malformed.")
        return None

    except Exception as e:
        print(f"UNKNOWN SYSTEM FAILURE: {e}")
        return None


active_config = load_server_config('ghost_file_that_does_not_exist.json')


print("\n--- FINAL BOOT CONFIGURATION ---")
print(active_config)
