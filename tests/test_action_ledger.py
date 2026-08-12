from phoenix_v52.automation import ActionLedger


def test_redaction_in_append():
    L = ActionLedger()
    e = L.append(
        action_type="x",
        target='password=secret123 token: abc',
        result_summary="ok",
        risk_level=1,
    )
    assert "secret123" not in e.target
    assert "abc" not in e.target or "<redacted>" in e.target
