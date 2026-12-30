import pytest

from transaction_fraud_lab.common import ContractError
from transaction_fraud_lab.synthetic import (
    generate,
    partition_chronological,
    recipient_lineage,
)

VALIDATION = "2026-01-25T00:00:00Z"
TEST = "2026-02-10T00:00:00Z"


def _pay(pid, recipient, when):
    return {
        "payment_id": f"syn-pay-{pid}",
        "organization_id": "syn-org-a",
        "sender_id": "syn-account-s1",
        "recipient_id": recipient,
        "occurred_at": when,
        "available_at": when,
        "amount_minor": 1000,
        "currency": "GBP",
        "channel": "account_transfer",
        "device_id": None,
    }


def test_recipient_lineage_boundary_and_counts():
    rows = [
        _pay("p3", "syn-account-r2", TEST),
        _pay("p2", "syn-account-r1", VALIDATION),
        _pay("p1", "syn-account-r1", "2026-01-01T00:00:00Z"),
    ]
    parts = partition_chronological(rows, VALIDATION, TEST)
    lineage = recipient_lineage(parts, VALIDATION, TEST)
    assert list(lineage) == ["syn-account-r1", "syn-account-r2"]
    assert lineage["syn-account-r1"]["first_partition"] == "train"
    assert lineage["syn-account-r1"]["payments"] == {"train": 1, "validation": 1, "test": 0}
    assert lineage["syn-account-r2"]["first_partition"] == "test"
    assert lineage["syn-account-r2"]["first_occurred_at"] == TEST


def test_recipient_lineage_covers_generated_payments():
    data = generate(7)
    parts = partition_chronological(data["payments"], VALIDATION, TEST)
    lineage = recipient_lineage(parts, VALIDATION, TEST)
    assert sum(sum(e["payments"].values()) for e in lineage.values()) == len(data["payments"])


def test_recipient_lineage_rejects_bad_input():
    rows = [
        _pay("p1", "syn-account-r1", "2026-01-01T00:00:00Z"),
        _pay("p2", "syn-account-r2", TEST),
    ]
    parts = partition_chronological(rows, VALIDATION, TEST)
    parts["train"].append(parts["test"].pop())
    with pytest.raises(ContractError):
        recipient_lineage(parts, VALIDATION, TEST)
    with pytest.raises(ContractError):
        recipient_lineage({"train": []}, VALIDATION, TEST)
