# from ollama import chat


# def summarize_text(text: str):
#     response = chat(
#         model="llama3.2:3b",
#         messages=[
#             {
#                 "role": "user",
#                 "content": f"Summarize this text:\n\n{text}"
#             }
#         ]
#     )

#     return response.message.content

# asynchrous code ---------------------------------------

from ollama import AsyncClient


async def summarize_text(text: str):

    client = AsyncClient()

    response = await client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": f"Summarize this text:\n\n{text}"
            }
        ]
    )

    return response.message.content


async def extract_keywords(text: str):

    client = AsyncClient()

    response = await client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": f"Extract 5 important keywords from this text:\n\n{text}"
            }
        ]
    )

    return response.message.content


async def generate_title(text: str):

    client = AsyncClient()

    response = await client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": f"Generate a short title for this text:\n\n{text}"
            }
        ]
    )

    return response.message.content