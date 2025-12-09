import socket
import threading

#receive messages
def receive_messages(client):
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                print("Disconnected from server.")
                client.close()
                break
            print(message)
        except:
            print("Connection lost. Exiting...")
            client.close()
            break

#send messages to the server
def send_messages(client):
    while True:
        message = input()
        if message.lower() == "bye":
            client.send(message.encode())
            print("Goodbye.")
            client.close()
            break
        else:
            client.send(message.encode())

#clinet start chat
def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 1254))

    print("Connecting to the chat server...")


    name_prompt = client.recv(1024).decode()
    print(name_prompt)

    name = input()
    client.send(name.encode())

    welcome_message = client.recv(1024).decode()
    print(welcome_message)


    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()


    send_messages(client)


if __name__ == "__main__":
    start_client()