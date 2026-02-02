code breakdown :
1. @router.get("/users/{user_id}", response_model=UserResponse) -
    Tells Python: “Modify the function defined below”
    This function will not behave like a normal function anymore
    FastAPI uses decorators to register API routes
    router is usually an APIRouter object from FastAPI.
    When you call client.get("/users/1") from test_users_api.py, FastAPI matches that HTTP method +
    path to the function decorated with @router.get("/users/{user_id}")
    and routes the call directly to that function and nowhere else.

2 .get(...) - Means this endpoint responds to HTTP GET requests

3. response_model=UserResponse -
    This is very important.
    UserResponse is a Pydantic model
    It defines:
        What fields the API should return
        Their data types
        Their structure
    FastAPI will:
        Validate returned data
        Filter extra fields
        Serialize it to JSON
        Document it in Swagger UI
        Even if your DB returns extra data → only what’s in UserResponse goes out

4. def get_user(user_id: int) -
    user_id must be an integer. FastAPI enforces this automatically.

5. flow - pytest launches the test code. test code sends a request, acting as a client
    in this scenario. @router will get the response, using user_id sent from client side
    validate the schema against the UserResponse defined in class UserResponse in model.
    The func get_user passes the client provided user_id as int, checks if the user is present
    and then raise either error or returns the response for user_id.
    FastAPI then:
    Takes returned dict. Validates against UserResponse. Serializes to JSON and sends response

