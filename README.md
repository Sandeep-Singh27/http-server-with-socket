# HTTP Server Using Python Sockets

A minimal HTTP server built from scratch using Python's low-level socket programming interface. The project explores the fundamentals of HTTP server communication by handling incoming HTTP requests and sending HTTP responses directly over TCP connections, without relying on web frameworks.

## Overview

The project implements a basic HTTP server using Python's built-in `socket` module.

The server binds to a configurable IP address and port, listens for incoming TCP connections, receives HTTP requests, and responds with a simple HTML page.

It provides a practical introduction to the underlying networking concepts involved in HTTP server implementation, including TCP connections, HTTP request reception, and HTTP response construction.

## Architecture

```text
             HTTP CLIENT                         HTTP SERVER
           ┌────────────────┐                 ┌──────────────────┐
           │                │                 │                  │
           │  Create HTTP   │                 │  Create Socket   │
           │    Request     │                 │        │         │
           │       │        │                 │  Bind IP & Port  │
           │       │        │                 │        │         │
           │  Establish TCP ├────────────────►│     Listen       │
           │   Connection   │                 │        │         │
           │       │        │                 │     Accept       │
           │       │        │                 │        │         │
           │  Send Request  ├────────────────►│  Receive Request │
           │                │                 │        │         │
           │                │                 │  Process Request │
           │                │                 │        │         │
           │ Receive HTTP   │◄────────────────┤  Send HTTP 200   │
           │   Response     │                 │   HTML Response  │
           │       │        │                 │        │         │
           │ Display HTML   │                 │  Close Client    │
           │                │                 │    Connection    │
           └────────────────┘                 └──────────────────┘
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Socket | TCP network communication |
| HTTP/1.1 | Application-layer communication protocol |
| python-dotenv | Environment variable management |
| os | Accessing environment configuration |

## Project Structure

```text
http-server-with-socket/
│
├── http_server.py    # TCP socket-based HTTP server implementation
└── .env              # Server IP address and port configuration
```
