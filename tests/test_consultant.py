import pytest
from consultant import StrategicConsultant

@pytest.fixture
def sc():
    return StrategicConsultant(name="test")

def test_intake(sc):
    r = sc.intake("Test problem", {"k": "v"}, ["c"], ["s"])
    assert "id" in r
    assert r["problem_statement"] == "Test problem"

def test_first_principles(sc):
    intake = sc.intake("We need to increase revenue by 10% within 3 months", {"monthly_visitors": 1000})
    fp = sc.first_principles_decompose(intake)
    assert "assumptions" in fp
    assert "fundamentals" in fp
    assert "reframed_problem" in fp

def test_second_order_analysis(sc):
    intake = sc.intake("Improve conversion", {})
    fp = sc.first_principles_decompose(intake)
    opts = ["Run an experiment", "Hire more salespeople"]
    res = sc.second_order_analysis(fp["reframed_problem"], opts)
    assert isinstance(res, list)
    assert all("option" in r for r in res)

def test_root_cause(sc):
    r = sc.root_cause_identification("Conversion decreased")
    assert "five_whys" in r
    assert "fishbone" in r

def test_ooda(sc):
    res = sc.ooda_loop(["obs1"], {"facts": []}, ["opt1","opt2"], iterations=2)
    assert "ooda_log" in res
    assert len(res["ooda_log"]) == 2

def test_generate_action_plan(sc):
    actions = [{"name":"A1","owner":"o","due":"TBD"}]
    plan = sc.generate_action_plan(actions, [{"name":"m","due":"TBD"}], {"k":"v"}, [{"title":"r"}])
    assert "actions" in plan
    md = sc.action_plan_to_markdown(plan)
    assert "# Action Plan" in md
