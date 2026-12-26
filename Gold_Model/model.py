# gold_predictor_with_fallback_v4.py
"""
Gold predictor with fallback data source:
- tries yfinance GC=F
- if fails, uses MetalpriceAPI (spot/historical)
- builds features, trains LightGBM
- saves models & scaler
- forecasts (days / months / years)
- Tkinter GUI, plotting, karat conversion, CSV export
- All prices now in Egyptian Pounds (EGP)
"""

import os
import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import lightgbm as lgb
import joblib
import matplotlib.pyplot as plt

# Optional fallback API
USE_FALLBACK = True
if USE_FALLBACK:
    try:
        from metalpriceapi.client import Client as MetalClient
    except ImportError:
        MetalClient = None

# For yfinance
import yfinance as yf

# -------------------------
# Config
# -------------------------
TICKER = "GC=F"
START_DATE = "2005-01-01"
END_DATE = datetime.date.today().isoformat()
GRAMS_PER_TROY_OUNCE = 31.1034768
KARATS = {"24K": 24, "21K": 21, "18K": 18, "14K": 14}

LGB_MODEL_FILE = "gold_lgb.txt"
SCALER_FILE = "scaler.joblib"

LAGS = [1, 2, 3, 7, 14, 30]
ROLL_WINDOWS = [7, 30, 90]

API_KEY = "b9bd6dc5a318da27590fa986e28369d9"  # ضع مفتاحك هنا إذا استخدمت fallback
USD_TO_EGP = 60.0  # سعر الصرف الحالي للدولار مقابل الجنيه المصري

# -------------------------
# Fetch gold data
# -------------------------
def fetch_gold_data():
    # 1) yfinance
    try:
        raw = yf.download(TICKER, start=START_DATE, end=END_DATE, progress=False)
        if raw is not None and not raw.empty:
            col = 'Adj Close' if 'Adj Close' in raw.columns else 'Close'
            df = raw[[col]].rename(columns={col: 'price_ounce'}).dropna()
            df.index = pd.to_datetime(df.index)
            df['price_per_gram'] = df['price_ounce'] / GRAMS_PER_TROY_OUNCE
            print("Using yfinance data, rows:", len(df))
            return df
    except Exception as e:
        print("yfinance failed:", e)

    # 2) fallback API
    if USE_FALLBACK and MetalClient is not None and API_KEY:
        print("Falling back to MetalpriceAPI")
        client = MetalClient(API_KEY)
        resp = client.fetch_time_series(base="USD", metal="XAU",
                                        start_date=START_DATE, end_date=END_DATE)
        data = resp.get('rates', {})
        if not data:
            raise RuntimeError("MetalpriceAPI returned no data")
        df2 = pd.DataFrame(list(data.items()), columns=['date', 'price_ounce'])
        df2['date'] = pd.to_datetime(df2['date'])
        df2 = df2.set_index('date').sort_index()
        df2['price_per_gram'] = df2['price_ounce'] / GRAMS_PER_TROY_OUNCE
        print("Using MetalpriceAPI data, rows:", len(df2))
        return df2

    raise RuntimeError("No data source available or API key missing")

# -------------------------
# Feature engineering
# -------------------------
def make_features(data):
    D = pd.DataFrame(index=data.index)
    D['y'] = data['price_per_gram']
    D['dayofweek'] = D.index.dayofweek
    D['month'] = D.index.month
    D['day'] = D.index.day
    for lag in LAGS:
        D[f'lag_{lag}'] = D['y'].shift(lag)
    for w in ROLL_WINDOWS:
        D[f'roll_mean_{w}'] = D['y'].shift(1).rolling(window=w).mean()
        D[f'roll_std_{w}'] = D['y'].shift(1).rolling(window=w).std()
    D = D.dropna()
    return D

# -------------------------
# Train LightGBM
# -------------------------
def train_lightgbm(X_train, y_train, X_val, y_val):
    train_ds = lgb.Dataset(X_train, y_train)
    val_ds = lgb.Dataset(X_val, y_val, reference=train_ds)
    params = {
        'objective': 'regression',
        'metric': 'rmse',
        'learning_rate': 0.05,
        'num_leaves': 31,
        'verbosity': -1,
        'seed': 42
    }
    model = lgb.train(
        params,
        train_ds,
        valid_sets=[train_ds, val_ds],
        num_boost_round=2000,
        callbacks=[lgb.early_stopping(stopping_rounds=50),
                   lgb.log_evaluation(200)]
    )
    model.save_model(LGB_MODEL_FILE)
    return model

# -------------------------
# Prepare data and model
# -------------------------
def prepare_models():
    df = fetch_gold_data()
    feat = make_features(df)
    split = int(len(feat)*0.8)
    X = feat.drop(columns=['y'])
    y = feat['y'].values
    scaler = StandardScaler()
    scaler.fit(X.values)
    joblib.dump(scaler, SCALER_FILE)
    X_train, X_val = X.iloc[:split], X.iloc[split:]
    y_train, y_val = y[:split], y[split:]
    lgb_model = train_lightgbm(X_train, y_train, X_val, y_val)
    return df, feat, scaler, lgb_model

# -------------------------
# Forecast n days
# -------------------------
def forecast_n_days(n, history_df, feature_df, scaler, model):
    hist = history_df.copy()
    feats = feature_df.copy()
    preds = []

    feature_cols = feats.columns.drop('y')

    for i in range(n):
        next_date = hist.index[-1] + pd.Timedelta(days=1)
        row = {}
        row['dayofweek'] = next_date.dayofweek
        row['month'] = next_date.month
        row['day'] = next_date.day
        for lag in LAGS:
            row[f'lag_{lag}'] = hist['price_per_gram'].iloc[-lag]
        for w in ROLL_WINDOWS:
            row[f'roll_mean_{w}'] = hist['price_per_gram'].shift(1).rolling(w).mean().iloc[-1]
            row[f'roll_std_{w}'] = hist['price_per_gram'].shift(1).rolling(w).std().iloc[-1]

        X_row = pd.DataFrame([row], index=[next_date])

        for col in feature_cols:
            if col not in X_row.columns:
                X_row[col] = 0.0
        X_row = X_row[feature_cols]
        X_row = X_row.ffill().bfill()

        pred = float(model.predict(X_row)[0])
        hist.loc[next_date, 'price_per_gram'] = pred
        feats = pd.concat([feats, X_row])
        preds.append((next_date, pred))

    return pd.DataFrame(preds, columns=['date','pred_price_per_gram']).set_index('date')

# -------------------------
# GUI
# -------------------------
class GoldApp:
    def __init__(self, root):
        self.root = root
        root.title("Gold Predictor with Fallback Data (EGP)")
        root.geometry("800x600")
        self.df = None
        self.feat = None
        self.scaler = None
        self.model = None
        self.forecast = None

        frame = ttk.Frame(root)
        frame.pack(pady=10)

        ttk.Button(frame, text="Load & Prepare Data", command=self.load_data).grid(row=0, column=0, padx=5)
        ttk.Button(frame, text="Predict Tomorrow", command=lambda: self.predict_days(1)).grid(row=0, column=1, padx=5)
        ttk.Button(frame, text="Predict 30 Days", command=lambda: self.predict_days(30)).grid(row=0, column=2, padx=5)
        ttk.Button(frame, text="Predict 365 Days", command=lambda: self.predict_days(365)).grid(row=0, column=3, padx=5)

        self.text = tk.Text(root, width=90, height=15, font=("Courier", 10))
        self.text.pack(pady=10)

        btn_frame = ttk.Frame(root)
        btn_frame.pack(pady=5)
        ttk.Button(btn_frame, text="Export CSV", command=self.export_csv).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Plot History + Forecast", command=self.plot).grid(row=0, column=1, padx=5)

    def load_data(self):
        try:
            self.df, self.feat, self.scaler, self.model = prepare_models()
            messagebox.showinfo("Ready", "Data & model ready.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def predict_days(self, n):
        if self.df is None or self.model is None:
            messagebox.showwarning("Not ready", "Load data first.")
            return
        self.forecast = forecast_n_days(n, self.df.copy(), self.feat.copy(), self.scaler, self.model)
        last = self.forecast['pred_price_per_gram'].iloc[-1]
        self.display_price(last, n)

    def display_price(self, base, n_days):
        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, f"Forecast after {n_days} days:\n\n")
        for name, k in KARATS.items():
            price = base * (k / 24.0) * USD_TO_EGP
            self.text.insert(tk.END, f"{name}: {price:.2f} EGP/gram\n")

    def export_csv(self):
        if self.forecast is None:
            messagebox.showwarning("No forecast", "Run prediction first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv")
        if not path:
            return
        df2 = self.forecast.copy()
        for name, k in KARATS.items():
            df2[f'price_{name}_EGP'] = df2['pred_price_per_gram'] * (k/24.0) * USD_TO_EGP
        df2.to_csv(path)
        messagebox.showinfo("Saved", f"Saved to {path}")

    def plot(self):
        if self.df is None:
            messagebox.showwarning("No data", "Load data first.")
            return
        fig, ax = plt.subplots(figsize=(8,4))
        hist = self.df['price_per_gram'] * USD_TO_EGP
        ax.plot(hist.index, hist.values, label='History')
        if self.forecast is not None:
            ax.plot(self.forecast.index, self.forecast['pred_price_per_gram'] * USD_TO_EGP,
                    label='Forecast', linestyle='--')
        ax.set_title("Gold price per gram — history + forecast (EGP)")
        ax.set_xlabel("Date")
        ax.set_ylabel("EGP / gram")
        ax.legend()
        plt.tight_layout()
        plt.show()

# -------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = GoldApp(root)
    root.mainloop()
