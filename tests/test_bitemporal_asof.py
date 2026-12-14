"""Issue #4 — bitemporal query must answer "as believed at asOf" without mutating stored facts.

A later fact for the same claimRef must not change what an earlier asOf sees.
Traceability: docs/ontology/v1.md:46-47 (bitemporal append-only; state "as believed at R"), INV-03a.
"""
import uuid
from datetime import date, datetime, timezone

import pytest

from hss.models import AcceptedFact
from hss.store import BitemporalStore

NOW = datetime(2024, 12, 2, tzinfo=timezone.utc)
T1 = datetime(2024, 1, 2, tzinfo=timezone.utc)
T2 = datetime(2024, 3, 2, tzinfo=timezone.utc)
T3 = datetime(2024, 5, 2, tzinfo=timezone.utc)


def _fact(fid, key, valid_from, recorded_at, valid_to=None):
    return AcceptedFact(id=fid, claimRef=key, validFrom=valid_from, validTo=valid_to, recordedAt=recorded_at, value={"id": fid})


def _ids(facts):
    return sorted(f.id for f in facts)


def _store_ab():
    # unique ids/claimRef: append() writes each fact to the real vault under its id
    key = f"issue4-{uuid.uuid4()}"
    a, b = f"A-{uuid.uuid4()}", f"B-{uuid.uuid4()}"
    s = BitemporalStore()
    s.append(_fact(a, key, date(2024, 1, 1), T1), now_dt=NOW)
    s.append(_fact(b, key, date(2024, 3, 1), T2), now_dt=NOW)
    return s, key, a, b


def test_earlier_asof_still_sees_prior_fact():
    s, _, a, b = _store_ab()
    assert _ids(s.query(date(2024, 4, 1), asOf=T1)) == [a]
    assert _ids(s.query(date(2024, 4, 1), asOf=T2)) == [b]
    assert _ids(s.query(date(2024, 2, 1), asOf=T2)) == [a]


def test_append_does_not_mutate_stored_fact():
    s, _, a, _ = _store_ab()
    stored_a = next(f for f in s.all_facts() if f.id == a)
    assert stored_a.validTo is None


def test_query_returns_effective_valid_to_as_of():
    s, _, _, _ = _store_ab()
    assert s.query(date(2024, 2, 1), asOf=T2)[0].validTo == date(2024, 3, 1)
    assert s.query(date(2024, 2, 1), asOf=T1)[0].validTo is None


def test_three_facts_asof_between_recordings():
    s, key, _, b = _store_ab()
    c = f"C-{uuid.uuid4()}"
    s.append(_fact(c, key, date(2024, 5, 1), T3), now_dt=NOW)
    assert _ids(s.query(date(2024, 6, 1), asOf=T2)) == [b]
    assert _ids(s.query(date(2024, 6, 1), asOf=T3)) == [c]
    assert _ids(s.query(date(2024, 4, 1), asOf=T3)) == [b]


def test_reload_from_vault_keeps_earlier_asof_answer():
    _, key, a, b = _store_ab()
    reloaded = BitemporalStore()
    reloaded.load_from_vault()
    mine = lambda facts: _ids(f for f in facts if f.claimRef == key)
    assert mine(reloaded.query(date(2024, 4, 1), asOf=T1)) == [a]
    assert mine(reloaded.query(date(2024, 4, 1), asOf=T2)) == [b]


@pytest.mark.parametrize(
    "late",
    [
        # new open fact not after the open prior
        lambda key: _fact(f"X-{uuid.uuid4()}", key, date(2024, 1, 1), T3),
        # new fact between A and B (inside A's implied period)
        lambda key: _fact(f"X-{uuid.uuid4()}", key, date(2024, 2, 1), T3),
    ],
)
def test_overlap_rejections_unchanged(late):
    s, key, _, _ = _store_ab()
    with pytest.raises(ValueError):
        s.append(late(key), now_dt=NOW)


def test_closed_fact_inside_open_prior_implied_period_rejected():
    key = f"issue4-{uuid.uuid4()}"
    s = BitemporalStore()
    s.append(_fact(f"A-{uuid.uuid4()}", key, date(2024, 1, 1), T1), now_dt=NOW)
    s.append(_fact(f"B-{uuid.uuid4()}", key, date(2024, 3, 1), T2, valid_to=date(2024, 4, 1)), now_dt=NOW)
    with pytest.raises(ValueError):
        s.append(_fact(f"X-{uuid.uuid4()}", key, date(2024, 2, 1), T3, valid_to=date(2024, 2, 10)), now_dt=NOW)
