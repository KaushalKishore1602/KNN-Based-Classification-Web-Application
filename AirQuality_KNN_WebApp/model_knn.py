# -*- coding: utf-8 -*-
"""
Created on Tue Dec 9 18:01:24 2025
@author: ky143
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (confusion_matrix, accuracy_score, classification_report, f1_score, precision_score, recall_score)
import warnings
warnings.filterwarnings("ignore")


def train_knn_model():
    df = pd.read_csv("Air_Quality (1).csv")

   
    df = df.drop(['Message', 'Start_Date'], axis=1)

    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

  
    plt.figure(figsize=(12, 7))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap of Numeric Features")
    plt.show()
    
    np.random.seed(44)
    ran = np.random.choice(df.index, size=int(0.90 * len(df)), replace=False)

   
    scaler = MinMaxScaler()
    norm = pd.DataFrame(scaler.fit_transform(df[numeric_cols]), columns=numeric_cols)

    x_train = norm.iloc[ran, :]
    x_test = norm.drop(ran)

    y_train = df.iloc[ran]['Geo Type Name']
    y_test = df.drop(ran)['Geo Type Name']

    knn = KNeighborsClassifier(n_neighbors=10)
    knn.fit(x_train, y_train)
    pred = knn.predict(x_test)

    acc = round(accuracy_score(y_test, pred), 2)
    cm = confusion_matrix(y_test, pred) * 100
    cls_report = classification_report(y_test, pred)

    f1 = round(f1_score(y_test, pred, average='macro'), 2)
    precision = round(precision_score(y_test, pred, average='macro'), 2)
    recall = round(recall_score(y_test, pred, average='macro'), 2)

    return knn, scaler, numeric_cols, acc, cm, cls_report, f1, precision, recall


def predict_knn(model, scaler, numeric_cols, input_values):
    df_input = pd.DataFrame([input_values], columns=numeric_cols)
    df_input_scaled = scaler.transform(df_input)
    return model.predict(df_input_scaled)[0]
