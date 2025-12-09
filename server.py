import socket
import threading

class ChatServer:
    # set the server
    def __init__(self, host='127.0.0.1', port=1254):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((host, port))
        self.server.listen()
        self.clients = []
        self.client_names = {}
        print("Server started. Waiting for connections...")

    # sends a message to all clients
    def send_all(self, message, sender=None):
        print(message)
        for client in self.clients:
            if client != sender: # ((but not the sender))
                try:
                    client.send(message.encode())
                except:
                    self.clients.remove(client)


    def handle_client(self, client):
        try:
            client.send("What is your name?".encode())
            name = client.recv(1024).decode().strip()

            if not name:
                client.send("You must enter a name!".encode())
                client.close()
                return

            self.client_names[client] = name
            self.clients.append(client)

            client.send(f"Hi {name}, you can start chatting with friends. Type 'bye' to exit.".encode())
            join_message = f"{name}: Has joined the chat"
            self.send_all(join_message, client)

            while True:
                message = client.recv(1024).decode().strip()
                if message.lower() == "bye":
                    exit_message = f"{name} has left the chat."
                    self.send_all(exit_message, client)
                    if client in self.clients:
                        self.clients.remove(client)
                    client.close()
                    break
                else:
                    self.send_all(f"{name}: {message}", client)

        except:
            if client in self.clients:
                self.clients.remove(client)

    # accepts new client
    def start(self):
        while True:
            client, address = self.server.accept()
            print(f"New connection from {address}")
            threading.Thread(target=self.handle_client, args=(client,)).start()


if __name__ == "__main__":
    # Start server
    chat_server = ChatServer()
    chat_server.start()