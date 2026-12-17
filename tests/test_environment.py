from pathfinder.environment import GridWorld

def test_blocked_move_and_route():
    world = GridWorld(("S#.","..G"),(0,0),(1,2))
    assert world.move("right") == {"ok":False,"error":"blocked"}
    assert world.move("down")["ok"] is True
    assert world.move("right")["ok"] is True
    assert world.move("right")["goal_reached"] is True
    assert world.is_complete()

def test_invalid_move_does_not_change_position():
    world = GridWorld(("SG",),(0,0),(0,1))
    assert not world.move("north")["ok"]
    assert world.position == (0,0)
