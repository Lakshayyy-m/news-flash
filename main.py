from fastapi import FastAPI

from GetNews import get_news

app = FastAPI()


@app.get("/get-news")
def get_news_endpoint():
    return get_news()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
