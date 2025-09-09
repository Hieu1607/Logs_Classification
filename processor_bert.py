import joblib
from sentence_transformers import SentenceTransformer

# Load the sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")
# Load the saved model and label encoder
classifier_model = joblib.load("models/log_classifier.joblib")


def classify_with_bert(log_message):

    # Encode the log message
    message_embedding = model.encode(log_message)

    # Make a prediction
    probabilities = classifier_model.predict_proba([message_embedding])[0]
    confidence = max(probabilities)
    if confidence < 0.5:
        return "Unclassified"
    predicted_class = classifier_model.predict([message_embedding])[0]
    return predicted_class


if __name__ == "__main__":
    test_logs = [
        "User User123 logged in.",
        "Backup started at 2023-10-01 02:00:00",
        "System updated to version 1.2.3",
        "File report.pdf uploaded successfully by user Alice",
        "Disk cleanup completed successfully.",
        "System reboot initiated by user Admin",
        "Account with ID 456 created by Admin",
        "Unrecognized log entry example.",
    ]

    for log in test_logs:
        print(f"Log: {log}\nClassified as: {classify_with_bert(log)}\n")
