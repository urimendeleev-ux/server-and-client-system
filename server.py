"""
Author name: Uri Mendeleev

Program Name: server

Date: 01.11.2025

Description: a server  that connects to the client and
receives commands from a connected client and returns:
current time - for the command "TIME"
random num between 1 - 10 - for the command "RAND"
name of server - for the command "NAME"
the server disconnects from the client for
the command - "EXIT"
"""

from datetime import datetime
import random
import socket
import logging

logging.basicConfig(
    filename="server.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s")

QUEUE_LEN = 1
MAX_PACKET = 1024


def time():
    """
    puts the current time of the server in a parameter
    :return: current_time - the server's current time
    """
    current_time = datetime.now().strftime("%H:%M")
    return current_time


def rand():
    """
    creates a random number between 1-10
    :return: num - the random number
    """
    num = random.randint(1,10)
    return str(num)


def main():
    """
    main function: a server  that connects to the client and receives
    commands from a connected client and returns:
    current time - for the command "TIME"
    random num between 1 - 10 - for the command "RAND"
    name of server - for the command "NAME"
    the server disconnects from the client for
    the command - "EXIT"
    """
    try:
        my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        my_socket.bind(('0.0.0.0', 6767))
        my_socket.listen(QUEUE_LEN)
        logging.info("The server is running")
        while True:
            client_socket, client_address = my_socket.accept()
            try:
                while True:
                    request = client_socket.recv(MAX_PACKET).decode()
                    print('server received ' + request)
                    if request == "EXIT":
                        client_socket.send("The server has disconnected".encode())
                        break
                    elif request == "TIME":
                        client_socket.send(time().encode())
                    elif request == "RAND":
                        client_socket.send(rand().encode())
                    elif request == "NAME":
                        client_socket.send("Uri".encode())
                    else:
                        client_socket.send("Unknown command please select a valid command".encode())
                client_socket.close()
                logging.info("The server has disconnected from the client")
            except socket.error as err:
                print('received socket error on client socket' + str(err))
    except socket.error as err:
        print('received socket error on server socket' + str(err))

if __name__ == "__main__":
    main()