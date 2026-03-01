def main():
    # This code says it's under the MIT license, but doesn't have a notice? Strange.
    # Here's the original code: https://gist.github.com/mdonkers/63e115cc0c79b4f6b8b3a6b797e485c7
    # Here's its author granting permission to use the code "however you like": https://gist.github.com/mdonkers/63e115cc0c79b4f6b8b3a6b797e485c7?permalink_comment_id=4471537#gistcomment-4471537
    """
    License: MIT License
    Copyright (c) 2023 Miel Donkers

    Very simple HTTP server in python for logging requests
    Usage::
        ./server.py [<port>]
    """
    from http.server import BaseHTTPRequestHandler, HTTPServer
    import logging
    import re

    class S(BaseHTTPRequestHandler):
        def respond(self, status):
            self.send_response(status)
            self.send_header('Content-type', 'image/svg+xml; charset=utf-8')

        def serve_file(self, filename, status, replacer = None, petpage = True):
            with open(filename, "r", encoding="utf-8") as file:
                self.respond(status)
                self.end_headers()

                page_content = file.read()
                if replacer:
                    page_content = page_content.replace(replacer[0], replacer[1])

                self.wfile.write(bytes(page_content, "utf-8"))

        def do_GET(self):
            # Incredibly basic security checks, in case someone (against their better judgement) decides to host this site for other people
            if ("\\" in self.path) or ('"' in self.path) or ("'" in self.path) or (".." in self.path) or ("<" in self.path):
                self.respond(400)
                self.end_headers()
                return

            if not "favicon.ico" in self.path:
                image = str(self.path.split(".")[0]).replace("/", "")
                visitor = str(self.path.split("?")[1]).replace("u=", "")
                if not re.fullmatch(r"\w{1,30}", visitor):
                    visitor = "anonymous user"

                try:
                    self.serve_file(f"{image}.svg", 200, ["#VISITOR", visitor])
                    return
                except FileNotFoundError:
                    self.respond(404)
                    self.end_headers()
                    return

    def run(server_class=HTTPServer, handler_class=S, port=80):
        logging.basicConfig(level=logging.INFO)
        server_address = ('', port)
        httpd = server_class(server_address, handler_class)
        logging.info('Go to localhost in a web browser to start browsing. Press Ctrl+C to quit\n')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        httpd.server_close()
        logging.info('Stopping httpd...\n')

    if __name__ == '__main__':
        from sys import argv

        if len(argv) == 2:
            run(port=int(argv[1]))
        else:
            run()

try:
    main()
except KeyboardInterrupt:
    pass