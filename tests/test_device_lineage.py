import pytest

from transaction_fraud_lab.common import ContractError
from transaction_fraud_lab.synthetic import device_lineage, partition_chronological

VALIDATION = "2026-01-25T00:00:00Z"
TEST = "2026-02-10T00:00:00Z"


def _pay(pid, device, when):
    return {
        "payment_id": f"syn-pay-{pid}",
        "organization_id": "syn-org-a",
        "sender_id": "syn-account-s1",
        "recipient_id": "syn-account-r1",
        "occurred_at": when,
        "available_at": when,
        "amount_minor": 1000,
        "currency": "GBP",
        "channel": "account_transfer",
        "device_id": device,
    }


def test_device_lineage_skips_missing_and_counts():
    rows = [
        _pay("p1", "syn-device-d1", "2026-01-01T00:00:00Z"),
        _pay("p2", None, "2026-01-02T00:00:00Z"),
        _pay("p3", "syn-device-d1", VALIDATION),
        _pay("p4", "syn-device-d2", TEST),
    ]
    parts = partition_chronological(rows, VALIDATION, TEST)
    lineage = device_lineage(parts, VALIDATION, TEST)
    assert list(lineage) == ["syn-device-d1", "syn-device-d2"]
    assert lineage["syn-device-d1"]["payments"] == {"train": 1, "validation": 1, "test": 0}
    assert lineage["syn-device-d2"]["first_partition"] == "test"
    assert lineage["syn-device-d2"]["first_occurred_at"] == TEST


def test_device_lineage_all_missing_is_empty():
    parts = partition_chronological([_pay("p1", None, TEST)], VALIDATION, TEST)
    assert device_lineage(parts, VALIDATION, TEST) == {}


def test_device_lineage_rejects_bad_input():
    rows = [_pay("p1", "syn-device-d1", "2026-01-01T00:00:00Z"), _pay("p2", "d2", TEST)]
    parts = partition_chronological(rows, VALIDATION, TEST)
    parts["train"].append(parts["test"].pop())
    with pytest.raises(ContractError):
        device_lineage(parts, VALIDATION, TEST)
    with pytest.raises(ContractError):
        device_lineage({"train": []}, VALIDATION, TEST)
