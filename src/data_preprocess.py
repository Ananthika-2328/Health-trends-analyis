import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from joblib import dump

def basic_clean(df):
    df = df.drop_duplicates()
    df['Sex'] = df['Sex'].map({'Male': 0, 'Female': 1})
    df['Visit_Date'] = pd.to_datetime(df['Visit_Date'], errors='coerce')
    return df

def impute_and_scale(df, features):
    imputer = SimpleImputer(strategy='mean')
    scaler = StandardScaler()

    X = df[features]
    X_imputed = imputer.fit_transform(X)
    X_scaled = scaler.fit_transform(X_imputed)

    dump(imputer, 'imputer.joblib')
    dump(scaler, 'scaler.joblib')

    return pd.DataFrame(X_scaled, columns=features, index=df.index)
