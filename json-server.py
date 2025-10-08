"""Module to handle requests"""

from http.server import HTTPServer
from views import get_all_orders, get_single_order, create_order, delete_order
from views import update_metal
from nss_handler import status, HandleRequests
import json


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

            response_body = get_all_orders(url)
            return self.response(response_body, status.HTTP_200_SUCCESS.value)

    def do_POST(self):
        """handle post requests"""

        url = self.parse_url(self.path)

        content_len = int(self.headers.get("content-length", 0))
        request_body = self.rfile.read(content_len)
        request_body = json.loads(request_body)

        if url["requested_resource"] == "orders":
            successfully_added = create_order(request_body)
            if successfully_added:
                return self.response("", status.HTTP_201_SUCCESS_CREATED.value)

    def do_DELETE(self):
        """Handle delete requests"""
        url = self.parse_url(self.path)

        if url["requested_resource"] == "orders":
            successfully_deleted = delete_order(url["pk"])
            if successfully_deleted:
                return self.response("", status.HTTP_200_SUCCESS.value)

    def do_PUT(self):
        """Handle Updates"""
        url = self.parse_url(self.path)

        content_len = int(self.headers.get("content-length", 0))
        request_body = self.rfile.read(content_len)
        request_body = json.loads(request_body)

        if url["requested_resource"] == "metals":
            successfully_updated = update_metal(url["pk"], request_body)
            if successfully_updated:
                return self.response("", status.HTTP_204_SUCCESS_NO_RESPONSE_BODY.value)
            else:
                return self.response(
                    "", status.HTTP_404_CLIENT_ERROR_RESOURCE_NOT_FOUND.value
                )


def main():
    """starts the server"""
    host = ""
    port = 8088
    HTTPServer((host, port), JSONServer).serve_forever()


if __name__ == "__main__":
    main()
