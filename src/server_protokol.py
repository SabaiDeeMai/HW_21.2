
from http.server import BaseHTTPRequestHandler

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):


    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        if self.path == "/":
            try:
                with open("src/contacts_page.html", "r", encoding="utf-8") as f:
                    data = f.read()
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(bytes(data, "utf-8"))
            except FileNotFoundError:
                self.send_error(404, "File Not Found")
        else:
            self.send_error(404, "Page Not Found")


    def do_POST(self):
        """ Метод для обработки POST-запросов """
        content_length = int(self.headers["Content-Length"])
        body = self.rfile.read(content_length)
        print(body)
        self.send_response(200)
        self.end_headers()
