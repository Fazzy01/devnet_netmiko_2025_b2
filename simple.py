from netmiko import ConnectHandler

R20 = {
    'device_type': 'cisco_ios',  
    'host': '192.168.88.20',      
    'username': 'devnet20',        
    'password': 'devnet20',    
    'secret': 'devnet20',   
}

# R10 = {
#     'device_type': 'cisco_ios',  
#     'host': '192.168.88.10',      
#     'username': 'devnet10',        
#     'password': 'devnet10',    
#     # 'secret': 'devnet10',   
# }

connection = ConnectHandler(**R20)

output = connection.send_command("show ip interface brief")
print(output)

connection.disconnect()