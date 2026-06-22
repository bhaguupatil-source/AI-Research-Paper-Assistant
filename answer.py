from tavily import TavilyClient

from config import TAVILY_API_KEY

from llm import llm


client = TavilyClient(
    api_key=TAVILY_API_KEY
)


def web_search(query):

    result = client.search(
        query=query,
        max_results=5
    )

    return result


def generate_answer(
        question,
        pdf_context):

    web_results = web_search(
        question
    )

    prompt = f"""
You are an expert AI Research Assistant.

Use the PDF context and web results
to answer accurately.

PDF Context:
{pdf_context}

Web Results:
{web_results}

Question:
{question}

Provide:

1. Detailed Answer
2. Key Findings
3. References
"""

    response = llm.invoke(prompt)

    return response.content