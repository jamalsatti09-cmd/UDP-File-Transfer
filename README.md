# UDP File Transfer System

A lightweight UDP-based file transfer system built in Python using socket programming.  
The project supports two-way file exchange (upload/download) and includes Wireshark-based network traffic analysis to study UDP packet behavior.

---

## 📝 Introduction
This project implements a basic UDP-based file transfer system consisting of a client and a server. Developed as part of the Computer Networks Lab, it demonstrates how file exchange can be performed over a connectionless protocol using UDP sockets.

The system supports:
- Uploading files from client to server
- Downloading files from server to client
- Listing available server files
- Packet analysis using Wireshark

---

## 🎯 Objective
The main objective of this project is to develop a functional file transfer system using UDP sockets that allows users to exchange files while understanding the challenges of unreliable transport protocols such as packet loss, ordering, and integrity handling.

---

## 🛠️ Technologies & Environment

- **Language:** Python
- **Protocol:** UDP (User Datagram Protocol)
- **Networking:** Socket Programming
- **Analysis Tool:** Wireshark
- **Environment:** Localhost or networked systems

---

## ⚙️ Working Mechanism

### 🔹 Server Side
- Initializes a UDP socket
- Listens for incoming client requests on a specified port
- Handles file lookup and file transmission

### 🔹 Client Side
- Connects to the server using the server IP address (e.g., `127.0.0.1`)
- Sends commands for upload/download operations
- Receives and stores files locally

---

## 📌 Supported Commands

### 📤 `uploadf`
Uploads a file from the client machine to the server.

### 📥 `listf`
Displays all files available on the server and allows downloading selected files.

### ❌ `close`
Gracefully terminates the application and closes the socket connection.

---

## 📂 Project Structure

```bash
UDP-File-Transfer/
│
├── client.py          # Handles client-side operations
├── server.py          # Handles server-side operations
│
├── ClientFiles/       # Stores downloaded client files
├── ServerFiles/       # Stores files available on server
│
└── README.md

📊 Network Analysis Using Wireshark

Wireshark was used to monitor loopback traffic and analyze UDP packet transmission during file exchange.

Observations
Multiple UDP packets are generated during file transfer
Each packet carries a portion of the file data
UDP does not establish a connection before transmission
No built-in reliability or acknowledgment mechanism exists in UDP
Learning Outcome

The project demonstrates how application-level logic can be used to handle file sequencing and integrity despite UDP being connectionless and unreliable.

🎓 Conclusion

This project successfully demonstrates the implementation of a UDP-based file transfer system using Python socket programming. It provides practical understanding of:

Transport layer communication
UDP protocol behavior
File transmission over unreliable networks
Network packet analysis using Wireshark

The project serves as a strong foundation for learning real-world networking concepts and socket programming.
