from netmiko import ConnectHandler

device = {
    'device_type': 'cisco_ios',  
    'host': '192.168.1.1',      
    'username': 'admin',        
    'password': 'password',    
    # 'secret': 'enablepass',   
}

# List of commands to run
commands = [
    'show version',
    'show ip interface brief',
]

try:
    # Establish SSH connection
    connection = ConnectHandler(**device)
    
    # Uncomment if you need to enter enable mode
    # connection.enable()
    
    # Send commands and print output
    for cmd in commands:
        print(f"\n=== Output of: {cmd} ===")
        output = connection.send_command(cmd)
        print(output)
    
    # Close the connection
    connection.disconnect()
    print("\nDisconnected from the device.")

except Exception as e:
    print(f"An error occurred: {str(e)}")