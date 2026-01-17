import os

from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

# Set USER_AGENT to identify requests (addresses warning)
os.environ["USER_AGENT"] = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
)


def get_news(url: str = "https://www.developer-tech.com/") -> str:
    """
    Fetches news from a tech website and returns formatted news articles.

    Args:
        url: The URL of the website to scrape (default: "https://www.developer-tech.com/")

    Returns:
        A string containing the first 10 news articles formatted in 2 sentences each.
    """
    loader = WebBaseLoader(url)

    docs = [doc.page_content for doc in loader.load()]
    model = ChatOpenAI()

    prompt = PromptTemplate(
        template="""
    You are given text scraped from a tech news website. From this text, extract the first 10 tech news items in a clear, concise, and natural way suitable for text-to-speech narration.

    Requirements:

    Begin with: "Here are the latest news from the tech world:"

    Present each news item as a short spoken update, with natural flow and no robotic tone.

    Don't include dates (e.g., "November 8") but omit the year.

    Remove any irrelevant text, links, or promotional material.

    Summarize each news story into a 2–3 sentence spoken-friendly summary that delivers real value to a listener — e.g., key updates, launches, or insights.

    Use a smooth transition between items, such as “Next up,” or “In other news.”
    And then give a smooth end.
    News -> {news}
    """,
        input_variables=["news"],
    )

    parser = StrOutputParser()

    chain = prompt | model | parser

    # Join all page contents into a single string
    news_text = "\n".join(docs)
    result = chain.invoke({"news": news_text})

    return result
