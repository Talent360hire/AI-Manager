import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except Exception:
    PROPHET_AVAILABLE = False

def linear_regression_forecast(history, periods=6):
    if not history:
        return [0]*periods
    if len(history) == 1:
        return [history[-1]]*periods
    X = np.arange(len(history)).reshape(-1,1)
    y = np.array(history)
    model = LinearRegression().fit(X, y)
    future_X = np.arange(len(history), len(history)+periods).reshape(-1,1)
    preds = model.predict(future_X).tolist()
    return [round(float(p),2) for p in preds]

def prophet_forecast(dates, values, periods=6, freq='M'):
    if not PROPHET_AVAILABLE:
        return linear_regression_forecast(values, periods), None
    if len(values) < 2:
        return [values[-1] if values else 0]*periods, None
    df = pd.DataFrame({'ds': pd.to_datetime(dates), 'y': values})
    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=periods, freq=freq)
    forecast = model.predict(future)
    preds = forecast[['ds','yhat','yhat_lower','yhat_upper']].tail(periods)
    results = []
    for _, row in preds.iterrows():
        results.append({'ds': row['ds'].strftime('%Y-%m-%d'), 'yhat': round(float(row['yhat']),2), 'lower': round(float(row['yhat_lower']),2), 'upper': round(float(row['yhat_upper']),2)})
    return results, forecast
