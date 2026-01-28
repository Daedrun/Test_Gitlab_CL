
import json
import re




class Application:
    def __init__(self):
        self.routes = []


    def route(self, pattern):
        def decorator(func):
            regex = "^" + re.sub(r"<(\w+)>", r"(?P<\1>[^/]+)", pattern) + "$"
            self.routes.append((re.compile(regex), func))
            return func
        return decorator


    def __call__(self, environ, start_response):
        path = environ.get("REQUEST_URI", "/")


        for regex, handler in self.routes:
            match = regex.match(path)
            if match:
                response_body = handler(**match.groupdict())


                start_response(
                    "200 OK",
                    [("Content-Type", "application/json")]
                )
                return [response_body.encode("utf-8")]

        start_response(
            "404 Not Found",
            [("Content-Type", "application/json")]
        )
        return [json.dumps({"error": "Not found"}).encode("utf-8")]

application = Application()

@application.route("/hello")
def say_hello():
    return json.dumps({"response": "Hello, world!"}, indent=4)

@application.route("/hello/<name>")
def say_hello_with_name(name: str):
    return json.dumps({"response": f"Hello, {name}!"}, indent=4)