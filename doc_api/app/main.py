from fastapi import FastAPI
from services.data_process import router

app = FastAPI(title="Document Processing API")

# Include the router
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Document Processing API"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



