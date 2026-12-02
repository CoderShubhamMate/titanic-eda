from eda import run_eda


def test_titanic_insights():
    res = run_eda()
    assert res["rows"] == 889
    assert res["class_1_survival"] > res["class_3_survival"]
