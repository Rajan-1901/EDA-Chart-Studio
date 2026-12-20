from chart_catalog import CHARTS, category_names, recommend_charts

def test_catalog_has_entries_and_categories():
    assert len(CHARTS) >= 40
    assert len(category_names()) >= 8

def test_chart_names_are_unique():
    names = [chart["name"] for chart in CHARTS]
    assert len(names) == len(set(names))

def test_recommendations_return_requested_goal_charts():
    charts = recommend_charts("Explore a relationship")
    names = [chart["name"] for chart in charts]
    assert "Scatter Plot" in names
    assert "Heatmap" in names

def test_catalog_entries_have_guidance():
    for chart in CHARTS:
        assert chart["name"]
        assert chart["category"]
        assert chart["what"]
        assert chart["when"]
        assert chart["avoid"]
