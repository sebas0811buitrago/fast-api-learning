from fastapi import FastAPI
from app.modules.bmi.routes import bmi as bmi_router

# 1 create endpoints for creating a new bmi record => add all validations necessary
# 2 create endpoint for reading all bmi records => add all validations necessary
# 3 add authentication
# 4 add authorization
# 5 add pagination to the read all endpoint
# 6 add filtering to the read all endpoint
# 7 add sorting to the read all endpoint
# 8 add testing to the endpoints

app = FastAPI()

app.include_router(bmi_router.router)
