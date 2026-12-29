from fastapi import APIRouter
from pydantic import SecretStr

from app.models.videogame import VideoGame

# Every Router gets set up like this:
router = APIRouter(
    prefix="/videogames", # HTTP Requests ending in /videogames will get routed here
    tags=["videogames"] # This labels this routers endpoints in Swagger
)

# Dummy data -------
games_db = [
    VideoGame(id=1, title="Pokemon Emerald", developer="Game Freak", secret_code=SecretStr("1234")),
    VideoGame(id=2, title="Quake 3", developer="id Software", secret_code=SecretStr("1234")),
    VideoGame(id=3, title="Destiny 2", developer="Bungie", secret_code=SecretStr("1234")),
    VideoGame(id=4, title="Sekiro", developer="FromSoftware"),
    VideoGame(id=5, title="Battlefield", developer="DICE")
]

# 2 routes - one to get all games and one to insert a new game

@router.get("/") # GET requests to /videogames will get routed here
async def get_all_games():
    return games_db

@router.post("/") # POST requests to /videogames will get routed here
async def insert_game(game:VideoGame):

    # Note that Pydantic will automatically validate the data against the constraints in the Model

    # TODO: some kind of non-pydantic validation (uniqueness?)

    games_db.append(game)

    return {"game": game}
