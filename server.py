# '''

#     Udp File transfer is simple project to show how file is transfer using Udp socket
#                        Copyright (C) 2018 Rahul Dangi

#     This program is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.

#     This program is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.

#     You should have received a copy of the GNU General Public License
#     along with this program. If not, see <http://www.gnu.org/licenses/>.

# '''



# import socket as sk
# from socket import *
# import os
# import sys
# import hashlib
# import time
# import datetime



# os.system('cls' if os.name == 'nt' else 'clear')
# print()
# print("\t\tWelcome to the UDP File Transfer Server...")
# time.sleep(0.2)
# print('''
#                       Udp
#         copyrights 2018 reserved by Rahul Dangi''')
# time.sleep(0.1)
# print('''
# This server is designed by Som Durgesh Gupta from JK Lakshmipat University,
# Jaipur.

# ''')
# time.sleep(0.9)
# print()

# # Variables used for UDP transfer
# host = "" # For server ip
# serverPort = 10000 # Server bind port
# clientPort = 10001 # client bind port
# buffer = 1024 # Buffer size of server
# data = "" # Data from client
# filePath = os.getcwd()+ "\\ServerFiles" # Path where files are stored
# logDict = {} #log datastructure for server

# #list of all commands
# LIST = "LIST" # Request for list of files
# FILE = "FILE" # Request for file to send
# NACK = "NACK" # Positive acknowledge regarding file transfer
# PACK =  "PACK" # Negatie acnowledge regarding file transfer
# CHECK = "CHECK" #sends checksum to client

# #Getting ip of server
# # host = sk.gethostbyname(sk.gethostname())
# host = "127.0.0.1"

# #checking for server directory and creating it if not exist
# if not os.path.exists(filePath):
#     os.mkdir(filePath) #creating if not exists

# #Create server socket
# print("Initializing server socket...")
# serverSocket = socket(AF_INET, SOCK_DGRAM)
# serverSocket.bind((host,serverPort))

# clientAddr = (host,clientPort) # Temporary saving of server address into client address

# def listen():
#     'Server will listen to clients and responde according to the commands'
#     print("Waiting for clients on port", serverPort, " for UDP connection...")
#     try:
#         data,clientAddr = serverSocket.recvfrom(buffer)
#     except ConnectionResetError:
#         print("Client connection lost due to some reason...")
#         listen() #return to listing again
#     print("Connected to client - ip:", clientAddr[0], " to port ", clientAddr[1])
#     data = data.decode("utf-8").strip()
#     if data == LIST:
#         sendList()
#         listen()
#     elif data[:4] == FILE:
#         data = data[5:].strip()
#         sendFile(filePath + "\\"+data)
#         listen()
#     elif data[:4] == NACK:
#         print("Data has not been received by client...")
#         currentTime = datetime.datetime.now()
#         putToLog(currentTime.strftime("%Y-%m-%d %H:%M"), clientAddr, data[4:].strip(),"FAILED")

#         #resend data to the client
#         print("Resending data to the client....")
#         sendFile(data[4:].strip())
#         listen()
#     elif data[:4] == PACK:
#         print("Data has been received by client...")
#         currentTime = datetime.datetime.now()
#         putToLog(currentTime.strftime("%Y-%m-%d %H:%M"), clientAddr, data[4:].strip(),"SUCCESS")
#         listen()
#     else:
#         print("Command Error from Client: ")
#         listen() #listen for clients
#     return

# def sendList():
#     'Sending list of files from the server'
#     print("Reading list of files from the server database....")
#     filesList = [] # list of all files on server
    
#     for root, dirs, files in os.walk(filePath):
#         for file in files:
#             relPath = os.path.relpath(root, filePath)
#             filesList.append(os.path.join(relPath,file))
            
#     allFiles = ""
#     # Converting list of files into long string
#     for item in filesList:
#         allFiles += item + "\t"

#     # Sending list of files to the client
#     print("Sending list of files to the client - ip: ",clientAddr[0], " to port ", clientAddr[1])
#     serverSocket.sendto(allFiles.encode("utf-8"), clientAddr)
#     print("Server sending list of files has been completed...")
#     return

# def sendFile(fileName):
#     'Sending file to the client'
#     #read data from file in byte format
#     #checking if file is exist or not!
#     if not os.path.exists(fileName):
#         print("Wrong file requested by client...")
#         serverSocket.sendto("Wrong file requested.".encode("utf-8"), clientAddr)
#         return
#     print("Making checksum for file (md5)...")
#     checkSum = hashlib.md5(open(fileName,"rb").read()).hexdigest()
#     print("checksum complete.")
#     time.sleep(0.5)
#     print("Reading file data and sending it to the client....")
#     file = open(fileName, "rb")
#     print("Sending checksum to the client...")
#     checkSum = CHECK + " " + checkSum
#     serverSocket.sendto(checkSum.encode("utf-8"), clientAddr)
#     print("chcksum has been sent to client - ip: ", clientAddr[0], " to port ", clientAddr[1])
#     print("Sending file in Synchronous mode...")
#     fileSize = int(os.path.getsize(fileName))
#     count = int(fileSize/buffer)+1
#     print(fileSize)
#     print("Sending file", fileName, " to the client...." )
#     time.sleep(0.5)
#     while(count != 0) :
#         fileData = file.read(buffer)
#         serverSocket.sendto(fileData, clientAddr)
#         time.sleep(0.02)
#         count -= 1
#     print("File has been sent to client")
#     print()
#     file.close() #closing file after sending the file
#     time.sleep(0.5)

# def putToLog(curDTime, cAddr, fName, message):
#     "Save log on the server for file transfer"
#     print("Managing log manager of server....")
#     tempList = [cAddr,fName, message]
#     logDict[curDTime] = tempList #saving in log of server
#     print(logDict)


# #///////////////////////////////////////SERVER START////////////////////////////////  
# listen() #LISTEN TO CLIENT









import socket as sk
from socket import *
import os
import sys
import hashlib
import time
import datetime

# Clear screen
os.system('cls' if os.name == 'nt' else 'clear')
print("\n\t\tWelcome to the UDP File Transfer Server...")
time.sleep(0.2)
print('''
This server is designed by Jamal and Moin from Air University,
Islamabad.
''')
time.sleep(0.9)
print()

# Setup
host = "127.0.0.1"  # localhost
serverPort = 10000
clientPort = 10001
buffer = 1024
filePath = os.path.join(os.getcwd(), "ServerFiles")
logDict = {}

# Constants
LIST = "LIST"
FILE = "FILE"
NACK = "NACK"
PACK = "PACK"
CHECK = "CHECK"
UPLOAD = "UPLOAD"

# Create ServerFiles directory if it doesn't exist
if not os.path.exists(filePath):
    os.mkdir(filePath)

print("Initializing server socket...")
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind((host, serverPort))

clientAddr = (host, clientPort)

def listen():
    print("Waiting for clients on port", serverPort, "for UDP connection...")
    while True:
        try:
            serverSocket.settimeout(None)  # Ensure socket blocks indefinitely
            data, clientAddr = serverSocket.recvfrom(buffer)
        except ConnectionResetError:
            print("Client connection lost...")
            continue
        except timeout:
            print("No data received: timeout.")
            continue

        print("Connected to client - ip:", clientAddr[0], " port:", clientAddr[1])
        data = data.decode("utf-8").strip()

        if data == LIST:
            sendList()
        elif data[:4] == FILE:
            fileName = data[5:].strip()
            sendFile(os.path.join(filePath, fileName))
        elif data[:4] == NACK:
            print("Client reported file transfer failure.")
            currentTime = datetime.datetime.now()
            putToLog(currentTime.strftime("%Y-%m-%d %H:%M"), clientAddr, data[4:].strip(), "FAILED")
            print("Resending file...")
            sendFile(os.path.join(filePath, data[4:].strip()))
        elif data[:4] == PACK:
            print("Client confirmed file transfer success.")
            currentTime = datetime.datetime.now()
            putToLog(currentTime.strftime("%Y-%m-%d %H:%M"), clientAddr, data[4:].strip(), "SUCCESS")
        elif data[:6] == UPLOAD:
            fileName = data[7:].strip()
            receiveFile(fileName)
        else:
            print("Received invalid command from client.")

def sendList():
    print("Fetching file list...")
    filesList = []
    for root, dirs, files in os.walk(filePath):
        for file in files:
            relPath = os.path.relpath(root, filePath)
            filesList.append(os.path.join(relPath, file))

    allFiles = "\t".join(filesList)
    print("Sending list to client:", clientAddr)
    serverSocket.sendto(allFiles.encode("utf-8"), clientAddr)
    print("File list sent.")

def sendFile(fileName):
    if not os.path.exists(fileName):
        print("Client requested a non-existent file.")
        serverSocket.sendto("Wrong file requested.".encode("utf-8"), clientAddr)
        return

    print("Generating checksum (MD5)...")
    checkSum = hashlib.md5(open(fileName, "rb").read()).hexdigest()
    print("Checksum:", checkSum)

    time.sleep(0.5)
    print("Reading and sending file to client...")

    with open(fileName, "rb") as file:
        checkSumMsg = CHECK + " " + checkSum
        serverSocket.sendto(checkSumMsg.encode("utf-8"), clientAddr)
        print("Checksum sent to client.")

        fileSize = os.path.getsize(fileName)
        count = (fileSize // buffer) + 1
        print(f"Sending file '{fileName}' ({fileSize} bytes) in {count} chunks...")

        while count != 0:
            fileData = file.read(buffer)
            serverSocket.sendto(fileData, clientAddr)
            time.sleep(0.02)  # Prevent packet loss
            count -= 1

    print("File transfer complete.\n")
    time.sleep(0.5)

def receiveFile(fileName):
    print(f"Receiving file '{fileName}' from client...")
    fullPath = os.path.join(filePath, fileName)
    serverSocket.settimeout(3)

    try:
        with open(fullPath, "wb") as f:
            while True:
                try:
                    data, _ = serverSocket.recvfrom(buffer)
                    if data.decode("utf-8", errors="ignore") == "EOF":
                        print("Received EOF marker.")
                        break
                    f.write(data)
                except timeout:
                    print("Timeout: file upload interrupted.")
                    break
    finally:
        serverSocket.settimeout(None)  # Reset timeout
    print(f"File '{fileName}' uploaded successfully.\n")

def putToLog(curDTime, cAddr, fName, message):
    print("Updating server log...")
    tempList = [cAddr, fName, message]
    logDict[curDTime] = tempList
    print("Log entry added:", curDTime, tempList)

# Start the server
listen()

