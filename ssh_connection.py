import paramiko
from concurrent.futures import ThreadPoolExecutor

# SSH credentials
USERNAME = "AnilReddy"
PASSWORD = "123456"

# List of IPs or hostnames
hosts = [
"SYSTEM-HOST-NAME-001",
"SYSTEM-HOST-NAME-002",
"SYSTEM-HOST-NAME-003",
"SYSTEM-HOST-NAME-004",
"SYSTEM-HOST-NAME-005",
"SYSTEM-HOST-NAME-006",
"SYSTEM-HOST-NAME-007",
"SYSTEM-HOST-NAME-008",
"SYSTEM-HOST-NAME-009",
"SYSTEM-HOST-NAME-010",
"SYSTEM-HOST-NAME-011",
"SYSTEM-HOST-NAME-012",
"SYSTEM-HOST-NAME-013",
"SYSTEM-HOST-NAME-014",
"SYSTEM-HOST-NAME-015",
"SYSTEM-HOST-NAME-016"
# Add more IPs or hostnames here
]


# Command to execute
# command = "sh /desktop/user/anil/powercycle.sh"
# command = "sudo rm -R /local/tmp"
# command = "sudo systemctl stop lrio.service"
# command = "sudo systemctl start lrio.service"
# command = "sudo systemctl status lrio.service"
# command = "sudo systemctl enable lrio.service"
# command = "uname -a"
# command = "sudo systemctl disable lrio.service"
# command = "sudo pkill python"

command = "sudo reboot"
# command = "sudo systemctl reboot"

def ssh_execute(host):
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(hostname=host, username=USERNAME, password=PASSWORD, timeout=10)

        stdin, stdout, stderr = client.exec_command(command)
        output = stdout.read().decode()
        error = stderr.read().decode()

        client.close()

        return f"[{host}] Output:\n{output}\nError:\n{error if error else 'None'}"
    except Exception as e:
        return f"[{host}] Connection failed: {str(e)}"

# Run commands in parallel
with ThreadPoolExecutor(max_workers=10) as executor:
    results = executor.map(ssh_execute, hosts)

# Print results
for result in results:
    print(result)
