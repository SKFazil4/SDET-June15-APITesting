from utils.schema_validator import SchemaValidator

def test_get_all_carts(api_client):
    response = api_client.get(f"/carts")

    json_data = response.json()
    schema_path = "schemas/get_carts_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )