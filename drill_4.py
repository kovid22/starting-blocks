with open("server.properties.txt", "r") as original_file:
    config_file = original_file.readlines()

with open("server_upgraded.properties", "w") as new_file:

    for line in config_file:
        if 'max-players' in line:
            new_file.write("max-players=100\n")
        else:
            new_file.write(line)

print("Server configuration upgraded successfully")
