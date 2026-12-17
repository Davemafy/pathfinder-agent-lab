import asyncio
from pathfinder.agent import Pathfinder
from pathfinder.environment import GridWorld

def tool(name, arguments=None):
    import json
    return {"tool_calls":[{"id":f"call-{name}-{id(arguments)}","type":"function","function":{"name":name,"arguments":json.dumps(arguments or {})}}]}

class FakeProvider:
    def __init__(self):
        self.replies = [
            tool("observe"),
            tool("move", {"direction":"right"}),
            tool("observe"),
            tool("move", {"direction":"down"}),
            tool("move", {"direction":"right"}),
            tool("move", {"direction":"right"}),
        ]
    async def decide(self, messages, tools):
        return self.replies.pop(0)

def test_agent_recovers_after_blocked_move():
    world = GridWorld(("S#.", "..G"), (0,0), (1,2))
    result = asyncio.run(Pathfinder(world, FakeProvider(), max_steps=10).run())
    assert result["success"] is True
    assert result["reason"] == "goal_predicate_true"
    assert any(item.get("result", {}).get("error") == "blocked" for item in result["trace"])
    assert world.position == (1,2)
