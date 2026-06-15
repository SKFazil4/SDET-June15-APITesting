from utils.schema_validator import SchemaValidator
from testdata.cart_data import update_cart_payload

def test_add_new_cart(api_client):
    payload = update_cart_payload()
    response = api_client.put(f"/carts/1", json=payload)

    json_data = response.json()
    schema_path = "schemas/add_cart_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )