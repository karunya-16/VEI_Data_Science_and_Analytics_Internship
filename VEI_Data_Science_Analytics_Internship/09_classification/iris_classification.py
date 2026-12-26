"""Iris flower classification with a Decision Tree model."""
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
print("\nClassification report:\n",
      classification_report(y_test, predictions, target_names=iris.target_names))
sample = [[5.1, 3.5, 1.4, 0.2]]
print("Sample prediction:", iris.target_names[model.predict(sample)[0]])
