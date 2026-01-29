import asyncio
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour

class HelloWorldBehav(OneShotBehaviour):
    async def run(self):
        print("Hello World! My agent is officially running.")
        await self.agent.stop()

class DummyAgent(Agent):
    async def setup(self):
        print("Agent starting...")
        self.add_behaviour(HelloWorldBehav())

async def main():
    # These MUST match what you typed in the 'register' command
    agent = DummyAgent("theodore@127.0.0.1", "password123") 
    await agent.start()
    await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())