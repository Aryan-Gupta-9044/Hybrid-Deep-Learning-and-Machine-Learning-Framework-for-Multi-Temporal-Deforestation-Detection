import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

X = np.load('data/images.npy')
y = np.load('data/labels.npy')

def create_patches(img, mask, size=64):
    patches, labels = [], []

    for i in range(0, img.shape[0]-size, size):
        for j in range(0, img.shape[1]-size, size):
            patch = img[i:i+size, j:j+size]
            label = mask[i:i+size, j:j+size]

            patches.append(patch)
            labels.append(label.mean() > 0.5)

    return np.array(patches), np.array(labels)

X_train, y_train = create_patches(X, y)

model = models.Sequential([
    layers.Conv2D(32,(3,3),activation='relu',input_shape=(64,64,3)),
    layers.MaxPooling2D(),
    layers.Conv2D(64,(3,3),activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64,activation='relu'),
    layers.Dense(1,activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

model.fit(X_train, y_train, epochs=10)

model.save('cnn_model.h5')