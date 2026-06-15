from utils.schema_validator import SchemaValidator

def test_get_cart_by_user(api_client):
    response = api_client.get(f"/carts/user/5")

    json_data = response.json()
    schema_path = "schemas/get_carts_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )