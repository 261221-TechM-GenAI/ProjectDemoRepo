from fastapi import APIRouter
from langchain_community.document_loaders import TextLoader
from pydantic import SecretStr, BaseModel

from app.models.videogame import VideoGame
from app.services.langchain_service import get_chain

# Every Router gets set up like this:
router = APIRouter(
    prefix="/videogames", # HTTP Requests ending in /videogames will get routed here
    tags=["videogames"] # This labels this routers endpoints in Swagger
)

# Dummy data -------
games_db = [
    VideoGame(id=1, title="Pokemon Emerald", developer="Game Freak", secret_code=SecretStr("1234"), genre="rpg", art_style="pixel"),
    VideoGame(id=2, title="Quake 3", developer="id Software", secret_code=SecretStr("1234"), genre="fps", art_style="3d"),
    VideoGame(id=3, title="Destiny 2", developer="Bungie", secret_code=SecretStr("1234"), genre="fps", art_style="3d"),
    VideoGame(id=4, title="Sekiro", developer="FromSoftware", genre="action", art_style="3d"),
    VideoGame(id=5, title="Battlefield", developer="DICE", genre="fps", art_style="3d")
]

# 3 routes - one to get all games, one to insert a new game, one to delete by id

@router.get("/") # GET requests to /videogames will get routed here
async def get_all_games():
    return games_db

@router.post("/") # POST requests to /videogames will get routed here
async def insert_game(game:VideoGame):

    # Note that Pydantic will automatically validate the data against the constraints in the Model

    """ Non-pydantic validation (assure unique IDs)
     I don't wanna loop through the entire DB (what if there are 20000000000 records?)

    I'm doing it anyway! I'll look into some alternative ways (hashing?)
    """
    for existing_game in games_db:
        if existing_game.id == game.id:
            raise ValueError(f"A game with ID {game.id} already exists.")

    games_db.append(game)

    return {"game": game}

# Note the {path variable}, which we'll pass in with each unique request
@router.delete("/{game_id}") # DELETE requests to /videogames/{game_id} will get routed here
async def delete_game(game_id: int):
    for existing_game in games_db:
        if existing_game.id == game_id:
            games_db.remove(existing_game)
            return {"message": f"Game with ID {game_id} ({existing_game.title}) has been deleted."}
    raise ValueError(f"No game found with ID {game_id}.")

# =============================================================================

# Let's make some endpoints with LLM access

# First, we need to import the chain we made in the service file
chain = get_chain()

# We'll also make a Pydantic model to model LLM chats
class ChatInputModel(BaseModel):
    input: str

# Basic chat endpoint - requests to /videogames/chat get routed here
@router.post("/chat")
async def general_chat(chat:ChatInputModel):
    # One liner that invokes the chain using the user's input
    return chain.invoke({"input": chat.input})

# RAG endpoint - we'll pass the chain some data that the LLM must use
# This endpoint is the same basic langchain chain, but it has the dummy DB data passed in
@router.post("/chat/rag")
async def rag_chat(chat:ChatInputModel):

    # When we invoke, we can add some extra prompt context to the chain

    return chain.invoke({
        "input": f"""
        Given this data on video games: {games_db}, answer the user's question: {chat.input} 
        Pull from the provided data FIRST, but feel free to mention other games if prompted. 
        If asked for suggestions, don't suggest game that are already in the database.
        If the answer isn't in the data, say "I don't know."
        """
    })

@router.post("/chat/summarize")
async def summarize_chat():

    # Load in the .txt using LangChain's TextLoader
    loader = TextLoader("app/starwars_rambling.txt", encoding="utf-8")

    # Extract the text into a LangChain Document object (lets us do cool stuff)
    document = loader.load()

    # Extract the first (and only) value into a variable
    text = document[0].page_content

    return chain.invoke({
        "input": f"""

        Hey Grandpa, summarize what my 8 year old son said to me:
        Here's what he said: {text}"""

        ##sdfdsfsdfds

    })