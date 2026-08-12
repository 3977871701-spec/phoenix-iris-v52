from phoenix_v52.automation import RiskLevel, classify_action, requires_confirmation


def test_read_low():
    assert classify_action("read_file") == RiskLevel.LOW


def test_payment_critical():
    assert classify_action("payment") == RiskLevel.CRITICAL


def test_confirmation_gate():
    assert requires_confirmation(RiskLevel.HIGH)
    assert not requires_confirmation(RiskLevel.MEDIUM)
