"""
Author name: Uri Mendeleev

Program Name: 2.6.client

Date: 01.11.2025

Description: a client that connects
to a server
the client sends command to the server:
TIME, NAME, RAND
and receives a massage from the server
from each command
the command EXIT disconnects the server
from the client
"""

import socket
import logging

logging.basicConfig(
    filename="2.6 client.LOG",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s")

MAX_BYTES = 4
MAX_PACKET = 1024

def main():
    """
    main function: a client that connects to
    a server
    the client sends command to the server:
    TIME, NAME, RAND
    and receives a massage from the server
    from each command
    the command EXIT disconnects the server
    from the client
    """
    exit_client = False
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.connect(('127.0.0.1', 6767))
        logging.info("Successfully connected to the server")
    except socket.error as err:
        print('received socket error ' + str(err))
    while not exit_client:
        user_input = input("please enter a command: ")
        while len(user_input.encode()) != MAX_BYTES:
            user_input = input("Please enter a valid command: ")
        if user_input == "EXIT":
            exit_client = True
        try:
            my_socket.send(user_input.encode())
            response = my_socket.recv(MAX_PACKET).decode()
            print("server sent: "+response)
        except socket.error as err:
            print('received socket error ' + str(err))
    my_socket.close()
    logging.info("Disconnected from the server")


if __name__ == "__main__":
    main()