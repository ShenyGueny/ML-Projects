# import libraries
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd

# read data
churn_df = pd.read_csv("telecom_churn_clean.csv")

#print(churn_df.head())
#print(churn_df.loc[0])

# clean data for fitting
x = churn_df[["total_day_charge", "total_day_calls"]].values
y = churn_df["churn"].values

# initiating knn model
knn = KNeighborsClassifier()

knn.fit(x, y) # fit model


# --- Fine-tuned model using all relevant features ---
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

# Drop row index and redundant minute columns (charge = minutes * fixed_rate).
# area_code is a 3-value categorical with weak churn signal so it's excluded.
churn_df2 = churn_df.drop(columns=["Unnamed: 0"])

# customer_service_calls is the strongest churn signal in telecom —
# frustrated customers call support before they leave.
features = [
    "account_length",
    "international_plan",    # churn spikes when usage exceeds plan value
    "voice_mail_plan",       # voicemail users are more engaged -> lower churn
    "number_vmail_messages",
    "total_day_calls",
    "total_day_charge",      # high day charges are the top cost-driven churn trigger
    "total_eve_calls",
    "total_eve_charge",
    "total_night_calls",
    "total_night_charge",
    "total_intl_calls",
    "total_intl_charge",
    "customer_service_calls",
]

X = churn_df2[features].values
y2 = churn_df2["churn"].values

# Stratify preserves the 14.5% churn rate in both splits
X_train, X_test, y_train, y_test = train_test_split(
    X, y2, test_size=0.2, random_state=42, stratify=y2
)

# StandardScaler is critical for KNN — without it, high-magnitude features
# (e.g. total_day_charge ~45) dominate distance calculations over binary flags.
# Fit only on training data to prevent data leakage into the test set.
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Search over k and weighting strategy.
# 'distance' weighting down-weights far neighbours, which helps with class imbalance.
param_grid = {
    "n_neighbors": range(1, 31),
    "weights": ["uniform", "distance"]
}
grid = GridSearchCV(
    KNeighborsClassifier(), param_grid, cv=5, scoring="f1", n_jobs=-1
)
grid.fit(X_train, y_train)

print(f"Best params : {grid.best_params_}")
print(f"CV F1 score : {grid.best_score_:.4f}\n")

knn_tuned = grid.best_estimator_
y_pred = knn_tuned.predict(X_test)
y_prob = knn_tuned.predict_proba(X_test)[:, 1]

print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=["No Churn", "Churn"]))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print(f"\nROC-AUC : {roc_auc_score(y_test, y_prob):.4f}")
