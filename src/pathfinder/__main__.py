import asyncio
from dotenv import load_dotenv
from .agent import Pathfinder
from .environment import GridWorld
from .provider import DahlProvider

async def main():
    load_dotenv()
    world = GridWorld(rows=("S..#.",".#...","...#.","#....","....G"),start=(0,0),goal=(4,4))
    result = await Pathfinder(world,DahlProvider()).run()
    print(result)
    if not result["success"]:
        raise SystemExit(1)

if __name__ == "__main__":
    asyncio.run(main())
