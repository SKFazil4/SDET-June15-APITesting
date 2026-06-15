import time
import requests


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        print(f"API Client initialized with base URL: {base_url}")

    # =========================
    # CORE WRAPPER METHOD
    # =========================
    def send_request(self, method, endpoint, **kwargs):

        url = f"{self.base_url}{endpoint}"

        print(f"--> {method.upper()} {url}")

        if kwargs:
            print(f"Request Params: {kwargs}")

        start_time = time.time()

        try:
            # handle json → requests uses json= instead of data=
            # if "json" in kwargs:
            #     kwargs["data"] = kwargs.pop("json")

            response = self.session.request(
                method=method.upper(),
                url=url,
                **kwargs
            )

            response_time = round((time.time() - start_time) * 1000, 2)

            # response body safely
            try:
                response_body = response.text
            except Exception:
                response_body = "<non-text response>"

            print(f"<-- Status Code: {response.status_code}")
            print(f"<-- Response Time: {response_time} ms")
            print(f"<-- Response Body: {response_body}")

            # attach custom attribute (like Playwright)
            response.response_time = response_time

            return response

        except Exception as e:
            print(f"Request failed: {method.upper()} {url} -> {e}")
            raise

    # =========================
    # CONVENIENCE METHODS
    # =========================
    def get(self, endpoint, **kwargs):
        return self.send_request("get", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.send_request("post", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.send_request("put", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.send_request("patch", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.send_request("delete", endpoint, **kwargs)

    def close(self):
        self.session.close()
        print("API Client closed")