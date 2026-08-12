from phoenix_v52.automation import BudgetGuard, BudgetLimits


def test_budget_blocks_actions():
    g = BudgetGuard(limits=BudgetLimits(max_actions=2))
    g.record_action()
    assert g.check()[0]
    g.record_action()
    ok, msg = g.check()
    assert not ok
    assert "动作" in msg


def test_budget_blocks_vision():
    g = BudgetGuard(limits=BudgetLimits(max_vision_calls=1))
    assert g.check()[0]
    g.record_action(vision=True)
    ok, msg = g.check()
    assert not ok
    assert "视觉" in msg
