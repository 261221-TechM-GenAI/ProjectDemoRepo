from fastapi import APIRouter

# Every Router gets set up like this:
router = APIRouter(
    prefix="/videogames", # HTTP Requests ending in /videogames will get routed here
    tags=["videogames"] # This labels this routers endpoints in Swagger
)

# Dummy data -------

# 2 routes - one to get all games and one to insert a new game

@router.get("/") # GET requests to /videogames will get routed here
async def get_all_games():
    return "hello"