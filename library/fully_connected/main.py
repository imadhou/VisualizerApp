import os
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from layers.linear_layer import LinearLayer
from model import Model


# read data
data_path = "../dataset/"
limit = 1000
size=(28, 28)
images = []
labels = []

print("reading dataset")
for label in os.listdir(data_path):
    label_path = os.path.join(data_path, label)
    if os.path.isdir(label_path):
        for image_file in os.listdir(label_path)[: limit]:
            image_path = os.path.join(label_path, image_file) 

            image = Image.open(image_path)
            image = image.resize(size)
            image = np.array(image) / 255.0 
            images.append(image[:,:,3].flatten())

            _label = [0 for i in range(0, 10)]
            _label[int(label)] = 1
            labels.append(np.array(_label))
images = np.array(images)
labels = np.array(labels)

print("dataset size: ", len(images))

# split data to train and test
x_train, x_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42, shuffle=True) 


first_layer = LinearLayer(28*28, 256, True, False, "relu")
second_layer = LinearLayer(256, 256, False, False, "relu")
third_layer = LinearLayer(256, 256, False, False, "relu")
last_layer = LinearLayer(256, 10, False, True)

ann = Model([first_layer, second_layer, third_layer, last_layer])
ann.fit(x_train, y_train, 5, 0.01)

index = 0
print("predicted", ann.predict(x_test[index]))
print("actuel", np.argmax(y_test[index]))

index = 708
print("predicted", ann.predict(x_test[index]))
print("actuel", np.argmax(y_test[index]))

index = 1500
print("predicted", ann.predict(x_test[index]))
print("actuel", np.argmax(y_test[index]))
