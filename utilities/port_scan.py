import asyncio
import socket


declares = ["run"]

type Arguments = tuple[int, str]


known_ports = [
    {"port": 21, "use_case": "FTP for file transfer"},
    {"port": 22, "use_case": "SSH / SFTP for encrypted remote shell and file transfer"},
    {"port": 25, "use_case": "SMTP for mail relay between servers"},
    {"port": 80, "use_case": "HTTP for cleartext web traffic"},
    {"port": 8080, "use_case": "HTTP for ALTERNATIVE cleartext web traffic"},
]
port_requests = {
    21: b"USER anonymous\r\n",
    22: b"SSH-2.0-PythonClient_1.0\r\n",
    25: b"HELO localhost\r\n",
    80: b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n",
    8080: b"GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
}



async def run(args: Arguments, requires):
    if not requires: return print("requires was not fufilled.")

    server = args[0]
    maxTimeout = 0
    try:
        maxTimeout = float(args[1]) if len(args) >= 2 else 5.0
    except (ValueError, IndexError):
        maxTimeout = 3.0


    index = 0
    while index < len(known_ports):
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            client.connect((server, int(known_ports[index]["port"])))
            client.settimeout(maxTimeout)
        except:
            print("try: " + str(known_ports[index]["port"]) + " failed")
            index+=1
            continue

        client.sendall(port_requests[known_ports[index]["port"]]) # char = bytes = data, less data = faster

        responses = []

        while True:
            try:
                response = client.recv(1024)
                if not response: break

                responses.append(response.decode(errors="replace"))

            except TimeoutError:
                break


        print("try: " + str(known_ports[index]["port"]) + " success.")
        # asyncio.create_task(subprocess.run(["clear"], shell=True))
        await requires["run"]('clear')

        for response in responses:
            if response == "": continue
            print(response)

        index+=1
