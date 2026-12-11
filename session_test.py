from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from pathlib import Path
from google.genai import types
from painting_judge.agent import root_agent
import asyncio
from google.genai import types
#Create a session
async def main():
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name="session_test",
        user_id="eddie"
    )
    user_message = types.Content(
        role="user",
        parts = [
            types.Part.from_text(text=input("What do you want to draw?"))
        ]
    )
    
    runner = Runner(
        agent=root_agent,
        app_name="session_test",
        session_service=session_service
    )
    async for event in runner.run_async(
        user_id="eddie",
        session_id = session.id,
        new_message = user_message
        
    ):
        print(event)

if __name__ == "__main__":
    asyncio.run(main())