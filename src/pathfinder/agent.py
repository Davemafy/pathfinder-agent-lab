import json
from .environment import GridWorld

TOOLS = [
    {"type":"function","function":{"name":"observe","description":"Inspect the map and current position.","parameters":{"type":"object","properties":{},"additionalProperties":False}}},
    {"type":"function","function":{"name":"move","description":"Move one cell.","parameters":{"type":"object","properties":{"direction":{"type":"string","enum":["up","down","left","right"]}},"required":["direction"],"additionalProperties":False}}},
]

class Pathfinder:
    def __init__(self, world: GridWorld, provider, max_steps: int = 40):
        self.world, self.provider, self.max_steps = world, provider, max_steps

    async def run(self) -> dict:
        messages = [
            {"role":"system","content":"Reach the goal using only the tools. Inspect first. After each move inspect again. If a move fails, do not repeat it blindly; revise your route."},
            {"role":"user","content":"Navigate from start to goal. Inspect the environment first."},
        ]
        trace = []
        for step in range(self.max_steps):
            reply = await self.provider.decide(messages, TOOLS)
            messages.append(reply)
            calls = reply.get("tool_calls") or []
            if not calls:
                trace.append({"step":step,"event":"no_tool_call","content":reply.get("content")})
                continue
            for call in calls:
                name = call["function"]["name"]
                args = json.loads(call["function"].get("arguments") or "{}")
                if name == "observe":
                    result = self.world.observe()
                elif name == "move":
                    result = self.world.move(args.get("direction", ""))
                else:
                    result = {"ok":False,"error":"tool_not_allowed"}
                trace.append({"step":step,"tool":name,"args":args,"result":result})
                messages.append({"role":"tool","tool_call_id":call["id"],"content":json.dumps(result)})
                if self.world.is_complete():
                    return {"success":True,"steps":step+1,"trace":trace}
        return {"success":self.world.is_complete(),"steps":self.max_steps,"trace":trace}
