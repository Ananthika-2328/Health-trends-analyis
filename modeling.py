def run_classification(df, features, target):
    # Convert categorical columns
    if 'Sex' in df.columns:
        df['Sex'] = df['Sex'].map({'Male': 0, 'Female': 1})
    
    df = df.dropna(subset=features + [target])

    X = df[features]
    y = df[target]

    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score, classification_report

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    print("\nModel Accuracy:", accuracy_score(y_test, preds))
    print("\nClassification Report:\n", classification_report(y_test, preds))
