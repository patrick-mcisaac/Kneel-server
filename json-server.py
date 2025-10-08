"""Module to handle requests"""

from http.server import HTTPServer
from views import get_all_orders, get_single_order
from nss_handler import status, HandleRequests


class JSONServer(HandleRequests):
    """handle server requests"""

    def do_GET(self):
        """handle get requests"""
        response_body = ""
        url = self.parse_url(self.path)

        if url["requested_resource"] == "orders":
            if url["pk"] != 0:
                response_body = get_single_order(url["pk"])
                return self.response(response_body, status.HTTP_200_SUCCESS.value)
            response_body = get_all_orders()
            return self.response(response_body, status.HTTP_200_SUCCESS.value)


def main():
    """starts the server"""
    host = ""
    port = 8088
    HTTPServer((host, port), JSONServer).serve_forever()


if __name__ == "__main__":
    main()
