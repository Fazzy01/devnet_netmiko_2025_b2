from netmiko import ConnectHandler

# Define router parameters
R10 = {
    'device_type': 'cisco_ios',  
    'host': '192.168.88.10',    
    'username': 'devnet10',        
    'password': 'devnet10',    
    'secret': 'devnet10',     # Enable password 
}

R20 = {
    'device_type': 'cisco_ios',  
    'host': '192.168.88.20',     
    'username': 'devnet20',        
    'password': 'devnet20',    
    'secret': 'devnet20',     # Enable password 
}

# List of commands to run on each router
commands = [
    'show version',
    'show ip interface brief',
]

def run_commands_on_device(device, device_name):
    try:
        print(f"\n=== Connecting to {device_name} ({device['host']}) ===")
        
        # Establish SSH connection
        connection = ConnectHandler(**device)
        
        # Enter enable mode
        connection.enable()
        
        # Send commands and print output
        for cmd in commands:
            print(f"\n{device_name}# {cmd}")
            output = connection.send_command(cmd)
            print(output)
        
        # Close the connection
        connection.disconnect()
        print(f"\nDisconnected from {device_name}")
        
        return True
    
    except Exception as e:
        print(f"An error occurred with {device_name}: {str(e)}")
        return False

# Execute on both routers
print("Starting network device checks...")
success_r10 = run_commands_on_device(R10, "R10")
success_r20 = run_commands_on_device(R20, "R20")

# Summary report
print("\n=== Execution Summary ===")
print(f"R10: {'Success' if success_r10 else 'Failed'}")
print(f"R11: {'Success' if success_r20 else 'Failed'}")