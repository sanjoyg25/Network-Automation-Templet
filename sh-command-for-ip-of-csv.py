from netmiko import ConnectHandler


# to extract IP address list from csv file
import csv
with open('hosts.csv') as csvfile:
    read_csv = csv.reader(csvfile, deliminator=';')
    ipaddr_list = []
    for row in read_csv:
        IPS = row[1]

        ip_list.append(IPS)
    print(ip_list)


# Using the ip address list from above, sending command to devices.
for ipaddr in ipaddr_list:
    device = ConnectHandler(device_type='cisco_ios_telnet', ip=ipaddr, user_name = 'cisco', password='cisco')

    print('###########################')
    output1 = device.send_command("sh run | hostname")
    output2 = device.send_command("sh ip int brief")
    output3 = device.send_command("sh ip route")
    
    print(output1)
    print("########################")
    print(output2)
    print("########################")
    print(output3)
    device.discinnect()


