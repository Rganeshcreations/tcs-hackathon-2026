from backend.main import app


def test_list_endpoints_publish_bounded_pagination():
    schema = app.openapi()

    for path in ("/findings", "/customers"):
        parameters = {
            parameter["name"]: parameter["schema"]
            for parameter in schema["paths"][path]["get"]["parameters"]
        }
        assert parameters["limit"]["minimum"] == 1
        assert parameters["limit"]["maximum"] == 250
        assert parameters["offset"]["minimum"] == 0
