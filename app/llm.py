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
                "content": (
                    "Summarize the following text in 2-3 concise sentences. "
                    "Return only the summary without introductions or explanations.\n\n"
                    f"{text}"
                )
            }
        ]
    )

    return response.message.content.strip()


async def extract_keywords(text: str):

    client = AsyncClient()

    response = await client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": (
                    "Extract exactly 5 important keywords or key phrases "
                    "from the following text. "
                    "Return only the keywords separated by commas. "
                    "Do not use numbering, bullet points, or explanations.\n\n"
                    f"{text}"
                )
            }
        ]
    )

    return [
        keyword.strip()
        for keyword in response.message.content.split(",")
        if keyword.strip()
    ]


async def generate_title(text: str):

    client = AsyncClient()

    response = await client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": (
                    "Generate one short, relevant title for the following text. "
                    "Return only the title. "
                    "Do not include quotation marks or explanations.\n\n"
                    f"{text}"
                )
            }
        ]
    )

    return response.message.content.strip().strip('"')
