from utils.schema_validator import SchemaValidator

def test_get_single_cart(api_client):
    response = api_client.get(f"/carts/1")

    json_data = response.json()
    schema_path = "schemas/get_cart_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )