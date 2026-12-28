
import paramiko
import shlex
from pathlib import Path
from getpass import getpass, getuser
from concurrent.futures import ThreadPoolExecutor

sites = ["RBS001", "RBS002", "RBS003"]

key_path = Path.home() / ".ssh/ran_lab_ed25519"

passphrase = getpass("SSH key passphrase: ")


def collect_site(site):

    with paramiko.SSHClient() as client:

        client.load_system_host_keys()

        client.set_missing_host_key_policy(paramiko.RejectPolicy())

        client.connect(
            hostname="127.0.0.1",
            port=2222,
            username=getuser(),
            key_filename=str(key_path),
            passphrase=passphrase or None,
            allow_agent=False,
            look_for_keys=False,
            timeout=10
        )

        pattern = shlex.quote(f" {site} ")

        command = (
            f'grep -F -- {pattern} '
            '"$HOME/Ericsson-RAN-Automation/data/amos_raw.log"'
        )

        stdin, stdout, stderr = client.exec_command(
            command, timeout=10
        )

        output = stdout.read().decode()
        error = stderr.read().decode()

        if stdout.channel.recv_exit_status() != 0:
            raise RuntimeError(f"{site}: {error or 'No records found'}")

        return output


with ThreadPoolExecutor(max_workers=3) as executor:

    results = list(executor.map(collect_site, sites))


for result in results:
    print(result.strip())

Path("data/amos_parallel.log").write_text("".join(results))

print("\nParallel collection completed successfully")
