from fastapi import APIRouter
from app.services.hello_service import get_hello_message, greet_by_name # Imports the service function

# import app.services.hello_service as hello_service -> Class-Based Services / another type of import stmt.
# You can access any function defined in that file using the prefix -> hello_service.get_hello_message()

router = APIRouter() # 1. Creates a specialized router instance

@router.get("/hello") # 2. Maps HTTP GET request to the /hello path
def hello_api():     # 3. The Controller function (Endpoint handler)
    # 4. Delegates business logic entirely to the Service Layer
    return {"message": get_hello_message()}
    
# 2. GET /hello/{name} → Path param
@router.get("/hello/{name}")
def hello_path_param(name: str):
    return {"message": greet_by_name(name)}

# 3. GET /hello-query → Query param
# Here, = "World" is default value for name (in case there is no Qry Parm in req). Making this Query Param as OPTIONAL.
@router.get("/hello-query")
def hello_query_param(name: str = "World"):
    return {"message": greet_by_name(name)}

# ---------------------------------------------------------------------------------------------

# Feature:
# Python FastAPI
# Java Spring Boot

# Declaration:
# Uses the APIRouter object and function decorators (@router.get).	
# Uses the @RestController class annotation and method annotations (@GetMapping).

# Mapping:
# Done via a decorator on a standard Python function: @router.get("/hello").	
# Done via a class method annotation on a method inside the class: @GetMapping("/hello").

# Service Integration:
# The service function (get_hello_message) is imported and called directly inside the controller function.	
# The service object is Injected into the controller class using @Autowired or constructor injection.

# Return Type:
# Returns a standard Python dict (dictionary). FastAPI automatically serializes this to a JSON response.	
# Returns a standard Java object (POJO) or a ResponseEntity<T>. Spring Boot uses Jackson to serialize this to JSON.

# Architecture:
# Functional/Procedural: You register functions to routes.	
# Object-Oriented (OO): Controllers are classes with methods representing endpoints.

# ---------------------------------------------------------------------------------------------