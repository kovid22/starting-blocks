def create_node_config(node_name, max_players, ram_gb):
    server_profile = {
        "node_name": node_name,
        "max_players": max_players,
        "ram_gb": ram_gb,
        "status": "pending_deployment"
    }
    return server_profile


cluster_nodes = []

for i in range(2):
    name = input("Enter your server name: ")
    max = int(input("Max Players: "))
    ram = int(input("RAM GB: "))

    new_config = create_node_config(name, max, ram)

    cluster_nodes.append(new_config)

for item in cluster_nodes:
    print(
        f"- Deploying {item['node_name']} with {item['ram_gb']}GB RAM. "
        f"Status: {item['status']}"
    )
