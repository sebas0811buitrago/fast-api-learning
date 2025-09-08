# OAuth2 is an open standard
# protocol that allows applications to securely access user data from other services without requiring users to share their passwords (adds authorization)

# Open ID connect => specification based on Oauth 2, (adds authentication)


# Open API : Specification for building apis 
    # it also defnes security schemes : api key, http bearer, HTTP basic auth, HTTP digest , oath2: implicit, clientCredentials. authorizationCod, passworde

from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/items/")
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
    return {"token": token}