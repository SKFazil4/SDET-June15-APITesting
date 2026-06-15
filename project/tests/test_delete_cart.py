from utils.schema_validator import SchemaValidator

def test_add_new_cart(api_client):
    response = api_client.delete(f"/carts/1")

    json_data = response.json()
    schema_path = "schemas/delete_cart_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )