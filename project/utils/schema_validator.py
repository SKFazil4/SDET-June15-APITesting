import json
from jsonschema import validate

class SchemaValidator:
    @staticmethod
    def validate_json_schema(response_data:dict|list, schema_path:str):
        with open(schema_path) as file:
            schema = json.load(file)

        validate(instance=response_data, schema=schema)