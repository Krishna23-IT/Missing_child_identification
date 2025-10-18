import os
import cv2
import numpy as np
from tensorflow.keras.applications import MobileNetV2
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
from sklearn.utils.multiclass import unique_labels

# Load and preprocess dataset
def load_images_from_folder(folder_path, image_size=(128, 128)):
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"Folder '{folder_path}' does not exist.")
    
    X, y = [], []
    labels = os.listdir(folder_path)
    label_map = {label: idx for idx, label in enumerate(labels)}

    for label in labels:
        label_folder = os.path.join(folder_path, label)
        for img_file in os.listdir(label_folder):
            img_path = os.path.join(label_folder, img_file)
            img = cv2.imread(img_path)
            if img is not None:
                img = cv2.resize(img, image_size)
                img = img / 255.0
                X.append(img)
                y.append(label_map[label])
    
    return np.array(X), np.array(y), label_map

# Path to your dataset
data_path = 'datasets'  # Make sure this matches the folder structure
X, y, label_map = load_images_from_folder(data_path)

# Extract features using MobileNetV2
mobilenet = MobileNetV2(weights='imagenet', include_top=False, pooling='avg', input_shape=(128,128,3))
features = mobilenet.predict(X)

# Train-test split (updated to use 50% test size for better balance with small dataset)
X_train, X_test, y_train, y_test = train_test_split(features, y, test_size=0.5, random_state=42)

# Train SVM
svm = SVC(kernel='linear')
svm.fit(X_train, y_train)

# Predict and evaluate
y_pred = svm.predict(X_test)
print(f"\n✅ Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# Handling the issue with the number of classes
labels = list(unique_labels(y_test, y_pred))  # Get unique classes from predictions and test labels
target_names = [name for name, idx in label_map.items() if idx in labels]

# Print classification report
print("\nClassification Report:\n", classification_report(y_test, y_pred, labels=labels, target_names=target_names))

# Predict new image (optional)
def predict_child(img_path):
    img = cv2.imread(img_path)
    img = cv2.resize(img, (128,128))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    feat = mobilenet.predict(img)
    pred = svm.predict(feat)
    for name, idx in label_map.items():
        if idx == pred[0]:
            return name

# Example test (uncomment to test):
# print("Predicted:", predict_child("datasets/child1/varsha1.jpg"))