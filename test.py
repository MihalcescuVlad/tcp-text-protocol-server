import socket

HOST = "127.0.0.1"
PORT = 3333
BUFFER_SIZE = 1024

def receive_full_message(sock):
    try:
        data = sock.recv(BUFFER_SIZE)
        if not data:
            return None

        string_data = data.decode('utf-8').strip()
        first_space = string_data.find(' ')

        if first_space == -1 or not string_data[:first_space].isdigit():
            return "Invalid response format from server"

        message_length = int(string_data[:first_space])
        full_data = string_data[first_space + 1:]
        remaining = message_length - len(full_data)

        while remaining > 0:
            data = sock.recv(BUFFER_SIZE)
            if not data:
                return None
            full_data += data.decode('utf-8')
            remaining -= len(data)

        return full_data
    except Exception as e:
        return f"Error: {e}"

def test_commands():
    commands = [
        "ADD key1 value1",
        "ADD key2 value2",
        "GET key1",
        "GET nonexistent",
        "LIST",
        "COUNT",
        "UPDATE key1 newvalue",
        "GET key1",
        "POP key2",
        "GET key2",
        "REMOVE key1",
        "LIST",
        "CLEAR",
        "LIST",
        "QUIT"
    ]

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("Connected to server. Sending test commands...")

        for cmd in commands:
            print(f"Sending: {cmd}")
            s.sendall(cmd.encode('utf-8'))
            response = receive_full_message(s)
            print(f"Response: {response}")
            if "Application closed" in response:
                break

if __name__ == "__main__":
    test_commands()