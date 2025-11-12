import logging

import uvicorn
from fastapi import FastAPI, HTTPException

from api.exceptions_handler import http_exception_handler
from api.routers import router
from api.settings import Settings

app = FastAPI()

app.include_router(router)
app.add_exception_handler(HTTPException, http_exception_handler)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    uvicorn.run(app, host="0.0.0.0", port=Settings.API_PORT)
