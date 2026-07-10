import json

with open('server_config.json', 'r') as file:
    config = json.load(file)

config['is_maintenance_mode'] = False
config['max_players'] = 150
config['banned_ips'].append('10.0.0.42')

with open('server_config_updated.json', 'w') as new_file:
    json.dump(config, new_file, indent=4)

print("JSON configuration successfully updated and saved.")
