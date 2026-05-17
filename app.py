from utilities.pydantic_examples import SearchRequest, build_search_response
from utilities.query_validation_transformation import handle_query
from utilities.logger import get_app_logger
from utilities.mem0 import mem0_memory

user_id = "user123"
email = "user@example.com"
query = "Find the product for sale"
tags = ["example", "demo"]

request_payload = {
        "user_id": user_id,
        "email": email,
        "query": query,
        "tags": tags
    }

logger = get_app_logger()
memory = mem0_memory()

# Pydantic demo
request = SearchRequest(**request_payload)
response = build_search_response(request)

print("Request model: ")
print(request.model_dump_json(indent=2))
print("Response model: ")
print(response.model_dump_json(indent=2))

print("------" * 25)

# Query validation and transformation demo
cleaned_response = handle_query(query)
print(cleaned_response)

print("------" * 25)

# Logging
logger.info(f"This is my cleaned response: {cleaned_response}")

print("------" * 25)

# Memory
memory.add(query, user_id=user_id)