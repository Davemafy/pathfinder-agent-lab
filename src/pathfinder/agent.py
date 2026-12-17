import json
from .environment import GridWorld

TOOLS = [
 {"type":"function","function":{"name":"observe","description":"Inspect map, current position and goal.","parameters":{"type":"object","properties":{},"additionalProperties":False}}},
 {"type":"function","function":{"name":"move","description":"Move one cell in a cardinal direction.","parameters":{"type":"object","properties":{"direction":{"type":"string","enum":["up","down","left","right"]}},"required":["direction"],"additionalProperties":False}}},
]

class Pathfinder:
 def __init__(self, world: GridWorld, provider, max_steps: int = 40):
  self.world, self.provider, self.max_steps = world, provider, max_steps

 async def run(self) -> dict:
  messages = [
   {"role":"system","content":"You are Pathfinder. Reach the goal using only the provided tools. Inspect first. Move one cell at a time and observe after moves. If a move fails, update your route; never repeat the same failed action without new evidence."},
   {"role":"user","content":"Navigate from start to goal. Inspect the environment first."},
  ]
  trace, action_count = [], 0
  for turn in range(self.max_steps):
   reply = await self.provider.decide(messages, TOOLS)
   messages.append(reply)
   calls = reply.get("tool_calls") or []
   if not calls:
    trace.append({"turn":turn,"event":"no_tool_call","content":reply.get("content")})
    messages.append({"role":"user","content":"Use an available tool to inspect or move. Continue."})
    continue
   for call in calls:
    action_count += 1
    if action_count > self.max_steps:
     return {"success":False,"steps":action_count,"reason":"action_budget_exhausted","trace":trace}
    name = call["function"]["name"]
    try:
     args = json.loads(call["function"].get("arguments") or "{}")
    except json.JSONDecodeError:
     args = {}
    if name == "observe":
     result = self.world.observe()
    elif name == "move":
     result = self.world.move(args.get("direction", ""))
    else:
     result = {"ok":False,"error":"tool_not_allowed"}
    trace.append({"turn":turn,"tool":name,"args":args,"result":result})
    messages.append({"role":"tool","tool_call_id":call["id"],"content":json.dumps(result)})
    if self.world.is_complete():
     return {"success":True,"steps":action_count,"reason":"goal_predicate_true","trace":trace}
  return {"success":self.world.is_complete(),"steps":action_count,"reason":"turn_budget_exhausted","trace":trace}
