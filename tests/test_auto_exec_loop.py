from phoenix_v52.automation import ActionLedger, BudgetGuard, BudgetLimits, StepOutcome, run_auto_exec_turn


def test_high_risk_blocked_without_confirm():
    g = BudgetGuard()
    L = ActionLedger()

    def exec_ok(name, args):
        return StepOutcome({"ok": True})

    out = run_auto_exec_turn(
        tool_name="send_message",
        tool_args={},
        guard=g,
        ledger=L,
        execute=exec_ok,
        user_confirmed_high_risk=False,
    )
    assert out.should_exit
    assert out.data["error"] == "high_risk_requires_confirmation"


def test_low_risk_runs():
    g = BudgetGuard(limits=BudgetLimits(max_actions=5))
    L = ActionLedger()

    def exec_ok(name, args):
        return StepOutcome({"read": "data"}, next_prompt="continue")

    out = run_auto_exec_turn(
        tool_name="read_file",
        tool_args={"path": "/tmp/x"},
        guard=g,
        ledger=L,
        execute=exec_ok,
    )
    assert not out.should_exit
    assert len(list(L)) == 1
