from utils.schema_validator import SchemaValidator
from testdata.cart_data import create_cart_payload

def test_add_new_cart(api_client):
    payload = create_cart_payload()
    response = api_client.post(f"/carts/add", json=payload)

    json_data = response.json()
    schema_path = "schemas/add_cart_schema.json"

    SchemaValidator.validate_json_schema(
        json_data,
        schema_path
    )