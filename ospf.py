from netmiko import ConnectHandler
import time

# Define the routers' parameters
r1 = {
    'device_type': 'cisco_ios',
    'host': '192.168.88.10',      
    'username': 'devnet10',
    'password': 'devnet10',
    'secret': 'devnet10',      # Enable password
}

r2 = {
    'device_type': 'cisco_ios',
    'host': '192.168.88.20',    
    'username': 'devnet20',
    'password': 'devnet20',
    'secret': 'devnet20',      # Enable password
}

# OSPF configuration commands for each router
ospf_config_r1 = [
    'router ospf 1',
    'network 10.0.1.0 0.0.0.255 area 0',
    'network 172.16.0.0 0.0.255.255 area 0',
]

ospf_config_r2 = [
    'router ospf 1',
    'network 192.168.0.0 0.0.0.255 area 0',
    'network 172.16.0.0 0.0.255.255 area 0',
]

# Verification commands
verify_commands = [
    'show ip ospf neighbor',
    'show ip route',
    'show ip ospf interface brief',
]

def configure_ospf(device, config_commands):
    try:
        # Establish SSH connection
        connection = ConnectHandler(**device)
        
        # Enter enable mode
        connection.enable()
        
        print(f"\n=== Configuring OSPF on {device['host']} ===")
        
        # Send configuration commands
        output = connection.send_config_set(config_commands)
        print(output)
        
        # Save configuration
        connection.send_command('write memory')
        
        # Verification
        print(f"\n=== Verification on {device['host']} ===")
        for cmd in verify_commands:
            print(f"\n{cmd}:")
            output = connection.send_command(cmd)
            print(output)
        
        # Close the connection
        connection.disconnect()
        print(f"\nDisconnected from {device['host']}")
        
    except Exception as e:
        print(f"An error occurred with {device['host']}: {str(e)}")

# Configure both routers
print("Starting OSPF configuration...")
configure_ospf(r1, ospf_config_r1)
time.sleep(5)  # Give some seconds for OSPF to establish
configure_ospf(r2, ospf_config_r2)

print("\nOSPF configuration completed on both routers!")