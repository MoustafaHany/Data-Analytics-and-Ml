"""
gold_predictor_app.py
Single-file app that:
- downloads gold futures (GC=F) from Yahoo Finance
- builds features
- trains/loads LightGBM and optional LSTM
- runs forecasts (iterative)
- provides a Tkinter GUI for user interaction:
    - Show Today's market prices (24K,21K,18K,14K)
    - Predict Tomorrow / Next 30 days / Next 365 days
    - (Optional) Retrain models from GUI
    - Export forecasts to CSV

Usage:
    python gold_predictor_app.py

Notes:
- LSTM training can be slow on CPU; by default the app will train LightGBM (fast).
- Models and scaler are stored in the working directory:
    - gold_lgb.txt
    - gold_lstm.h5 (only if LSTM trained)
    - scaler.joblib
"""
import os
import datetime
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import pandas as pd
import yfinance as yf
from sklearn.model_selection import TimeSeriesSplit
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error
import lightgbm as lgb
import joblib
import matplotlib.pyplot as plt

# Optional deep model (LSTM)
USE_LSTM = True   # set False to disable LSTM training/prediction to save time/resources
TRAIN_LSTM_IN_GUI = False  # set True if you want the GUI "Retrain" to also train LSTM (slow)

if USE_LSTM:
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense
    from tensorflow.keras.callbacks import EarlyStopping

# -------------------------
# Config
# -------------------------
TICKER = "GC=F"
START_DATE = "2005-01-01"
END_DATE = datetime.date.today().isoformat()
GRAMS_PER_TROY_OUNCE = 31.1034768
KARATS = {"24K": 24, "21K": 21, "18K": 18, "14K": 14}

LGB_MODEL_FILE = "gold_lgb.txt"
LSTM_MODEL_FILE = "gold_lstm.h5"
SCALER_FILE = "scaler.joblib"

# Feature parameters
LAGS = [1, 2, 3, 7, 14, 30]
ROLL_WINDOWS = [7, 30, 90]
SEQ_LEN = 30  # for LSTM

# -------------------------
# Utilities: data & features
# -------------------------
def fetch_gold_data(ticker=TICKER, start=START_DATE, end=END_DATE):
    print("Downloading data:", ticker, start, end)
    raw = yf.download(ticker, start=start, end=end, progress=False)
    if raw.empty:
        raise RuntimeError("No data downloaded for ticker: " + ticker)
    col = 'Adj Close' if 'Adj Close' in raw.columns else 'Close'
    df = raw[[col]].rename(columns={col: 'price_ounce'}).dropna()
    df.index = pd.to_datetime(df.index)
    df['price_per_gram'] = df['price_ounce'] / GRAMS_PER_TROY_OUNCE
    return df

def make_features(data: pd.DataFrame, target_col='price_per_gram'):
    D = pd.DataFrame(index=data.index)
    D['y'] = data[target_col]
    # date features
    D['dayofweek'] = D.index.dayofweek
    D['month'] = D.index.month
    D['day'] = D.index.day
    # lags
    for lag in LAGS:
        D[f'lag_{lag}'] = D['y'].shift(lag)
    # rolling stats (based on previous values)
    for w in ROLL_WINDOWS:
        D[f'roll_mean_{w}'] = D['y'].shift(1).rolling(window=w).mean()
        D[f'roll_std_{w}'] = D['y'].shift(1).rolling(window=w).std()
    D = D.dropna()
    return D

# sequence maker for LSTM
def create_sequences(X: np.ndarray, y: np.ndarray, seq_len=SEQ_LEN):
    Xs, ys = [], []
    for i in range(seq_len, len(X)):
        Xs.append(X[i - seq_len:i])
        ys.append(y[i])
    return np.array(Xs), np.array(ys)

# -------------------------
# Modeling: LightGBM + optional LSTM
# -------------------------
def train_lightgbm(X_train, y_train, X_val, y_val):
    lgb_train = lgb.Dataset(X_train, y_train)
    lgb_val = lgb.Dataset(X_val, y_val, reference=lgb_train)
    params = {
        'objective': 'regression',
        'metric': 'rmse',
        'learning_rate': 0.05,
        'num_leaves': 31,
        'verbosity': -1,
        'seed': 42
    }
    print("Training LightGBM...")
    model = lgb.train(params, lgb_train, valid_sets=[lgb_train, lgb_val],
                      num_boost_round=2000, early_stopping_rounds=50, verbose_eval=200)
    model.save_model(LGB_MODEL_FILE)
    print("LightGBM saved to", LGB_MODEL_FILE)
    return model

def build_lstm_model(input_shape):
    model = Sequential([
        LSTM(64, input_shape=input_shape, return_sequences=False),
        Dense(32, activation='relu'),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    return model

def train_lstm(Xs_train, ys_train, Xs_val, ys_val, epochs=60, batch_size=32):
    print("Training LSTM (this may take long on CPU)...")
    model = build_lstm_model((Xs_train.shape[1], Xs_train.shape[2]))
    early = EarlyStopping(monitor='val_loss', patience=8, restore_best_weights=True)
    history = model.fit(Xs_train, ys_train, validation_data=(Xs_val, ys_val),
                        epochs=epochs, batch_size=batch_size, callbacks=[early], verbose=2)
    model.save(LSTM_MODEL_FILE)
    print("LSTM saved to", LSTM_MODEL_FILE)
    return model, history

# -------------------------
# Forecasting: iterative
# -------------------------
def forecast_iterative(n_days, history_df, feature_df, scaler_obj, model_lgb, model_lstm=None):
    """
    Iteratively forecast n_days ahead.
    - history_df: original df with price_per_gram
    - feature_df: features (same columns used for training) up to last known date
    - scaler_obj: fitted scaler for features used by LSTM (and optionally LGB if you scaled)
    - model_lgb: trained LightGBM
    - model_lstm: trained LSTM or None
    Returns DataFrame index=forecast_date, columns ['pred_price_per_gram']
    """
    hist = history_df.copy()
    feats = feature_df.copy()
    preds = []

    for i in range(n_days):
        next_date = hist.index[-1] + pd.Timedelta(days=1)
        # build feature row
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
        X_row = X_row[feats.columns]  # enforce same order
        X_row = X_row.fillna(method='ffill').fillna(method='bfill')

        # LGB pred (features are raw)
        pred_lgb = model_lgb.predict(X_row)[0]

        # LSTM pred (if available)
        pred_lstm = None
        if model_lstm is not None:
            # take last SEQ_LEN rows of feats (use original feats + this new row appended)
            temp_feats = pd.concat([feats, X_row])
            # scale
            scaled = scaler_obj.transform(temp_feats.values[-SEQ_LEN:])
            Xl = np.expand_dims(scaled, axis=0)  # shape (1, seq_len, nfeat)
            pred_lstm = float(model_lstm.predict(Xl).flatten()[0])

        # ensemble
        if pred_lstm is not None:
            pred = 0.5 * pred_lgb + 0.5 * pred_lstm
        else:
            pred = float(pred_lgb)

        # append
        hist.loc[next_date, 'price_per_gram'] = pred
        feats = pd.concat([feats, X_row])
        preds.append((next_date, pred))

    out = pd.DataFrame(preds, columns=['date', 'pred_price_per_gram']).set_index('date')
    return out

# -------------------------
# High-level: prepare, train or load
# -------------------------
def prepare_and_train(retrain=False, train_lstm_flag=False):
    """
    - downloads data
    - builds features
    - fits scaler on feature matrix
    - trains LightGBM (always) and optionally LSTM
    - returns: df, feature_df, scaler, lgb_model, lstm_model (or None)
    """
    df = fetch_gold_data()
    feat = make_features(df)

    # split (80/20 time-based)
    split_idx = int(len(feat) * 0.8)
    X_all = feat.drop(columns=['y'])
    y_all = feat['y'].values
    X_train, X_val = X_all.iloc[:split_idx], X_all.iloc[split_idx:]
    y_train, y_val = y_all[:split_idx], y_all[split_idx:]

    # scaler for LSTM (scale features)
    scaler = StandardScaler()
    scaler.fit(X_train.values)
    joblib.dump(scaler, SCALER_FILE)

    # Load or train LGB
    lgb_model = None
    if not retrain and os.path.exists(LGB_MODEL_FILE):
        try:
            lgb_model = lgb.Booster(model_file=LGB_MODEL_FILE)
            print("Loaded LightGBM from", LGB_MODEL_FILE)
        except Exception as e:
            print("Failed loading LGB:", e)
            lgb_model = train_lightgbm(X_train, y_train, X_val, y_val)
    else:
        lgb_model = train_lightgbm(X_train, y_train, X_val, y_val)

    lstm_model = None
    if USE_LSTM and (train_lstm_flag or (not retrain and os.path.exists(LSTM_MODEL_FILE))):
        if not retrain and os.path.exists(LSTM_MODEL_FILE):
            try:
                lstm_model = tf.keras.models.load_model(LSTM_MODEL_FILE)
                print("Loaded LSTM from", LSTM_MODEL_FILE)
            except Exception as e:
                print("Failed loading LSTM:", e)
                if train_lstm_flag:
                    # train LSTM
                    Xs_all = scaler.transform(X_all.values)
                    Xs, ys = create_sequences(Xs_all, feat['y'].values, SEQ_LEN)
                    # split
                    train_cut = split_idx - SEQ_LEN
                    Xs_train, Xs_val = Xs[:train_cut], Xs[train_cut:]
                    ys_train, ys_val = ys[:train_cut], ys[train_cut:]
                    lstm_model, _ = train_lstm(Xs_train, ys_train, Xs_val, ys_val)
        elif train_lstm_flag:
            # Train LSTM from scratch
            Xs_all = scaler.transform(X_all.values)
            Xs, ys = create_sequences(Xs_all, feat['y'].values, SEQ_LEN)
            train_cut = split_idx - SEQ_LEN
            Xs_train, Xs_val = Xs[:train_cut], Xs[train_cut:]
            ys_train, ys_val = ys[:train_cut], ys[train_cut:]
            lstm_model, _ = train_lstm(Xs_train, ys_train, Xs_val, ys_val)

    return df, X_all, scaler, lgb_model, lstm_model

# -------------------------
# GUI
# -------------------------
class GoldApp:
    def __init__(self, root):
        self.root = root
        root.title("Gold Price Predictor (24K,21K,18K,14K)")
        root.geometry("720x520")
        root.resizable(False, False)

        # status & internal placeholders
        self.df = None
        self.feature_df = None
        self.scaler = None
        self.lgb_model = None
        self.lstm_model = None
        self.forecast_df = None

        # UI layout
        title = ttk.Label(root, text="Gold Price Predictor", font=("Segoe UI", 18, "bold"))
        title.pack(pady=8)

        subtitle = ttk.Label(root, text="Predict 24K / 21K / 18K / 14K prices per gram using AI models", font=("Segoe UI", 10))
        subtitle.pack()

        btn_frame = ttk.Frame(root)
        btn_frame.pack(pady=12)

        ttk.Button(btn_frame, text="Load / Prepare Models", command=self.threaded_prepare).grid(row=0, column=0, padx=10, pady=6)
        ttk.Button(btn_frame, text="Predict Today's Market", command=self.show_today).grid(row=0, column=1, padx=10, pady=6)
        ttk.Button(btn_frame, text="Predict Tomorrow", command=self.threaded_predict_tomorrow).grid(row=0, column=2, padx=10, pady=6)
        ttk.Button(btn_frame, text="Predict Next 30 Days", command=self.threaded_predict_30).grid(row=1, column=0, padx=10, pady=6)
        ttk.Button(btn_frame, text="Predict Next 365 Days", command=self.threaded_predict_365).grid(row=1, column=1, padx=10, pady=6)
        ttk.Button(btn_frame, text="Retrain Models (LGB fast, LSTM optional)", command=self.threaded_retrain).grid(row=1, column=2, padx=10, pady=6)

        # Results textbox
        self.result_text = tk.Text(root, wrap="none", width=86, height=14, font=("Courier", 11))
        self.result_text.pack(pady=12)

        # Export & Plot buttons
        bottom_frame = ttk.Frame(root)
        bottom_frame.pack(pady=6)
        ttk.Button(bottom_frame, text="Export Forecast CSV", command=self.export_csv).grid(row=0, column=0, padx=8)
        ttk.Button(bottom_frame, text="Plot Last 180 Days + Forecast", command=self.threaded_plot).grid(row=0, column=1, padx=8)

        # status label
        self.status_var = tk.StringVar(value="Status: idle")
        self.status_lbl = ttk.Label(root, textvariable=self.status_var)
        self.status_lbl.pack(pady=6)

    # threading helpers so GUI doesn't freeze
    def threaded_prepare(self):
        t = threading.Thread(target=self.prepare_models, daemon=True)
        t.start()

    def threaded_retrain(self):
        t = threading.Thread(target=self.retrain_models, daemon=True)
        t.start()

    def threaded_predict_tomorrow(self):
        t = threading.Thread(target=self.predict_tomorrow, daemon=True)
        t.start()

    def threaded_predict_30(self):
        t = threading.Thread(target=self.predict_n_days, args=(30,), daemon=True)
        t.start()

    def threaded_predict_365(self):
        t = threading.Thread(target=self.predict_n_days, args=(365,), daemon=True)
        t.start()

    def threaded_plot(self):
        t = threading.Thread(target=self.plot_history_and_forecast, daemon=True)
        t.start()

    # core actions
    def set_status(self, msg):
        self.status_var.set("Status: " + msg)
        print(msg)

    def prepare_models(self):
        try:
            self.set_status("Preparing & loading models...")
            df, feat, scaler, lgb_model, lstm_model = prepare_and_train(retrain=False, train_lstm_flag=False)
            self.df = df
            self.feature_df = feat
            self.scaler = scaler
            self.lgb_model = lgb_model
            self.lstm_model = lstm_model
            self.set_status("Models ready.")
            messagebox.showinfo("Ready", "Models loaded/prepared. You can now run predictions.")
        except Exception as e:
            self.set_status("Error preparing models.")
            messagebox.showerror("Error", str(e))

    def retrain_models(self):
        try:
            self.set_status("Retraining models (LightGBM)...")
            # retrain LGB always; optionally LSTM (controlled by TRAIN_LSTM_IN_GUI)
            df = fetch_gold_data()
            feat = make_features(df)
            split_idx = int(len(feat) * 0.8)
            X_all = feat.drop(columns=['y'])
            y_all = feat['y'].values
            X_train, X_val = X_all.iloc[:split_idx], X_all.iloc[split_idx:]
            y_train, y_val = y_all[:split_idx], y_all[split_idx:]
            # scaler
            scaler = StandardScaler()
            scaler.fit(X_train.values)
            joblib.dump(scaler, SCALER_FILE)
            lgb_model = train_lightgbm(X_train, y_train, X_val, y_val)
            lstm_model = None
            if USE_LSTM and TRAIN_LSTM_IN_GUI:
                # train LSTM (slow)
                Xs_all = scaler.transform(X_all.values)
                Xs, ys = create_sequences(Xs_all, feat['y'].values, SEQ_LEN)
                train_cut = split_idx - SEQ_LEN
                Xs_train, Xs_val = Xs[:train_cut], Xs[train_cut:]
                ys_train, ys_val = ys[:train_cut], ys[train_cut:]
                lstm_model, _ = train_lstm(Xs_train, ys_train, Xs_val, ys_val)
            self.df = df
            self.feature_df = feat
            self.scaler = scaler
            self.lgb_model = lgb_model
            self.lstm_model = lstm_model
            self.set_status("Retrain complete.")
            messagebox.showinfo("Retrain", "Retraining completed.")
        except Exception as e:
            self.set_status("Error retraining.")
            messagebox.showerror("Retrain Error", str(e))

    def show_today(self):
        if self.df is None:
            messagebox.showwarning("Not ready", "Please click 'Load / Prepare Models' first.")
            return
        latest = self.df.iloc[-1]['price_per_gram']
        self._display_prices(latest, title="Today's Market Prices (per gram)")

    def predict_tomorrow(self):
        if self.df is None or self.lgb_model is None:
            messagebox.showwarning("Not ready", "Please click 'Load / Prepare Models' first.")
            return
        self.set_status("Predicting tomorrow...")
        out = forecast_iterative(1, self.df.copy(), self.feature_df.copy(), self.scaler, self.lgb_model, self.lstm_model)
        value = float(out['pred_price_per_gram'].iloc[0])
        self.forecast_df = out
        self._display_prices(value, title="Prediction for Tomorrow (per gram)")
        self.set_status("Prediction done.")

    def predict_n_days(self, n):
        if self.df is None or self.lgb_model is None:
            messagebox.showwarning("Not ready", "Please click 'Load / Prepare Models' first.")
            return
        self.set_status(f"Predicting next {n} days...")
        out = forecast_iterative(n, self.df.copy(), self.feature_df.copy(), self.scaler, self.lgb_model, self.lstm_model)
        self.forecast_df = out
        last_date = out.index[-1].strftime("%Y-%m-%d")
        last_price = float(out['pred_price_per_gram'].iloc[-1])
        self._display_prices(last_price, title=f"Prediction on {last_date} (per gram) — last day of forecast")
        self.set_status("Prediction done.")

    def export_csv(self):
        if self.forecast_df is None:
            messagebox.showwarning("No forecast", "No forecast data to export. Run a prediction first.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files","*.csv")])
        if not file_path:
            return
        # include karat columns
        out = self.forecast_df.copy()
        for name, k in KARATS.items():
            out[f'price_{name}_gram'] = out['pred_price_per_gram'] * (k/24.0)
        out.to_csv(file_path)
        messagebox.showinfo("Exported", f"Forecast exported to {file_path}")

    def _display_prices(self, base_price, title="Prices"):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, title + "\n\n")
        self.result_text.insert(tk.END, f"Base (24K per-gram proxy): {base_price:.6f} USD/gram\n\n")
        for name, k in KARATS.items():
            price = base_price * (k / 24.0)
            self.result_text.insert(tk.END, f"{name}: {price:.6f} USD/gram\n")
        self.result_text.insert(tk.END, "\n(Prices exclude labor/markup.)\n")

    def plot_history_and_forecast(self):
        if self.df is None:
            messagebox.showwarning("No data", "Please load/prepare models first.")
            return
        # prepare series
        hist = self.df['price_per_gram'].copy()
        last180 = hist.iloc[-180:]
        plt.figure(figsize=(10, 5))
        plt.plot(last180.index, last180.values, label='Historical (last 180 days)')
        if self.forecast_df is not None:
            plt.plot(self.forecast_df.index, self.forecast_df['pred_price_per_gram'], label='Forecast')
        plt.legend()
        plt.title("Gold price per gram — historical + forecast")
        plt.xlabel("Date")
        plt.ylabel("USD / gram")
        plt.tight_layout()
        plt.show()

# -------------------------
# Run app
# -------------------------
def main():
    root = tk.Tk()
    app = GoldApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
