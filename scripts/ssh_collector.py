
import paramiko
from pathlib import Path
from getpass import getpass, getuser

host = "127.0.0.1"
port = 2222
username = getuser()

key_path = Path.home() / ".ssh/ran_lab_ed25519"

passphrase = getpass("SSH key passphrase: ")

with paramiko.SSHClient() as client:

    client.load_system_host_keys()

    client.set_missing_host_key_policy(paramiko.RejectPolicy())

    client.connect(
        hostname=host,
        port=port,
        username=username,
        key_filename=str(key_path),
        passphrase=passphrase or None,
        allow_agent=False,
        look_for_keys=False,
        timeout=10
    )

    print("SSH connection established successfully")

    command = 'cat "$HOME/Ericsson-RAN-Automation/data/amos_raw.log"'

    stdin, stdout, stderr = client.exec_command(command, timeout=10)

    output = stdout.read().decode()
    error = stderr.read().decode()

    exit_code = stdout.channel.recv_exit_status()

    if exit_code != 0:
        print(f"Command failed: {error}")
        raise SystemExit(1)

    Path("data/amos_remote.log").write_text(output)

    print(output)
    print("Remote data collected successfully")

