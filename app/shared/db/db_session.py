import os
from sqlmodel import Field, SQLModel, create_engine
from sqlmodel import Field, Session, SQLModel, create_engine, select
from dotenv import load_dotenv


load_dotenv()


class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None


# Get an environment variable
url_bd = os.environ.get('DATABASE_URL', '')

engine = create_engine(url_bd, echo=True)

print(url_bd, "database created")


SQLModel.metadata.create_all(engine)
