import cv2
import os
import numpy as np

print("Бағдарлама басталды...")

data_path = "dataset"   # dataset папкасы
people = os.listdir(data_path)

faces = []
labels = []

for label, person in enumerate(people):
    person_path = os.path.join(data_path, person)

    for image_name in os.listdir(person_path):
        img_path = os.path.join(person_path, image_name)

        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        if img is None:
            continue

        img = cv2.resize(img, (200, 200))  # Барлық суретті бір өлшемге келтіру

        faces.append(img)
        labels.append(label)

faces = np.array(faces)
labels = np.array(labels)

# LBPH модель құру
model = cv2.face.LBPHFaceRecognizer_create()

# Модельді үйрету
model.train(faces, labels)

# Модельді сақтау
model.save("face_model.xml")

print("Модель сәтті сақталды!")