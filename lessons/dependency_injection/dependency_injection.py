from typing import Annotated

from fastapi import Depends, FastAPI

# Whenever a new request arrives, FastAPI will take care of:

# Calling your dependency ("dependable") function with the correct parameters.
# Get the result from your function.
# Assign that result to the parameter in your path operation function.


app = FastAPI()


async def common_parameters(q: str | None = None, skip: int = 0, limit: int = 100):
    return {"q": q, "skip": skip, "limit": limit}


@app.get("/items/")
async def read_items(commons: Annotated[dict, Depends(common_parameters)]):
    return commons


CommonsDep = Annotated[dict, Depends(common_parameters)]


@app.get("/users/")
async def read_users(commons: CommonsDep):
    return commons