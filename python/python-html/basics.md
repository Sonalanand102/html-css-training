client : A device or application that requests a service or resource.

1. google chrome
2. safari 
3. firefox
4. A mobile application

server : A program or computer that receives requests, processes them and sends responses.

examples : 

1. A python web server 
2. A node.js server
3. A Django application

Note : A browser is a client. A Python program can act as a server.

client/ browser -> webpage/menu -> http request(API request)/waiter recieves order -> python server will process the request/ kitchen prepares the food -> http response(API response)/ waiter serving the food

HTTP fundamentals.

HTTP : Hypertext Transfer Protocol.

It is a communication protocol used by clients and servers to exchange information.

HTTP Request : A request is sent by the client to the server.

A request can contain:
- HTTP method (GET, POST, PUT, PATCH, DELETE)
- URL/path (endpoint)
- Headers (Content-Type : Content-Type tells the browser what kind of content it received.)
- Body (optional)

HTTP Response : The server sends a response to the client.

Status Codes : 

200 - OK
201 - Created
301 - Moved Permanently
400 - Bad Request
403 - Forbidden
404 - Not found
500 - Internal server error

http://localhost:8000/students

http : protocol
localhost : hostname
8000 : port
/students - path

127.0.0.1 : IP Address : This is the IPv4 loopback address. It refers to the current computer.

Note : Python is a programming language, but it can also be used to create a server that listens for browser requests and sends responses.

Python includes a built-in module called http.server.

=========================================
GET Method - query parameters
ex : http://localhost:8000/search?name=Rahul

POST Method - Request Body





