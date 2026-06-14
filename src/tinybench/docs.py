import argparse
from functools import partial
import http.server
import socketserver
import sys

from importlib.resources import files

DEFAULT_PORT = 8000


def main(argv):
    cmdline = argparse.ArgumentParser(description="Local docs server for tinybench")
    cmdline.add_argument('port', nargs='?', type=int, default=DEFAULT_PORT, help='port to listen on')
    opts = cmdline.parse_args(argv)

    root = files('tinybench.html')

    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(root))

    try:
        with socketserver.TCPServer(("", opts.port), handler) as httpd:
            print(f'Open http://localhost:{opts.port}/')
            httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main(sys.argv[1:])
