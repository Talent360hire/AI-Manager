def generate_insights(snapshot: dict, forecast: dict = None):
    revenue = float(snapshot.get('revenue', 0) or 0)
    expenses = float(snapshot.get('expenses', 0) or 0)
    churn = float(snapshot.get('churn_rate', 0) or 0)
    suggestions = []
    profit_margin = (revenue - expenses)/revenue if revenue else 0
    if churn > 0.05:
        suggestions.append({'id':'ret_1','title':'Reduce churn','text':'Run retention campaign','expected_impact_pct':3})
    if profit_margin < 0.2:
        suggestions.append({'id':'cost_1','title':'Cut costs','text':'Audit expenses for 5% savings','expected_impact_pct':5})
    if not suggestions:
        suggestions.append({'id':'diag_1','title':'Run diagnostics','text':'Metrics stable; run diagnostics','expected_impact_pct':1})
    return suggestions
