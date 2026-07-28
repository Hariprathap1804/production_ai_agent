from groq import Groq

from app.config import settings


client = Groq(
    api_key=settings.GROQ_API_KEY
)


async def ask_llm(question: str):

    response = client.chat.completions.create(

        model=settings.MODEL_NAME,

        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI Assistant."
            },
            {
                "role": "user",
                "content": question
            }
        ]

    )

    return response.choices[0].message.content