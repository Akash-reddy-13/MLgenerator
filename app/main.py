import streamlit as st
import os
import base64
from jinja2 import Environment, FileSystemLoader

# Anomaly Detection
from sidebars.anomaly_detection_sidebars import kNN_ad_sidebar
from sidebars.anomaly_detection_sidebars import LOF_sidebar
from sidebars.anomaly_detection_sidebars import iForest_sidebar

# Classification
from sidebars.classification_sidebars import kNN_sidebar
from sidebars.classification_sidebars import SVM_sidebar
from sidebars.classification_sidebars import Logistic_Regression_sidebar
from sidebars.classification_sidebars import RF_sidebar
from sidebars.classification_sidebars import Decision_Trees_sidebar

# Clustering
from sidebars.clustering_sidebars import DBSCAN_sidebar
from sidebars.clustering_sidebars import KMEANS_sidebar
from sidebars.clustering_sidebars import OPTICS_sidebar
from sidebars.clustering_sidebars import BIRCH_sidebar


def header(text):
    l = int((70 - len(text)) / 2)
    return "#" + '=' * (l - 1) + " " + text + " " + '=' * l


def download_button(code, filename, text="Download (.py)"):
    b64 = base64.b64encode(code.encode()).decode()
    href = f'<a download="{filename}" href="data:file/txt;base64,{b64}">{text}</a>'
    st.markdown(href, unsafe_allow_html=True)


# Page Title
st.title("Machine Learning Code Generator")

"""
[![Star](https://img.shields.io/github/stars/durgeshsamariya/MLgenerator.svg?logo=github&style=social)](https://github.com/durgeshsamariya/MLgenerator/stargazers)
&nbsp[![GitHub issues](https://img.shields.io/github/issues/durgeshsamariya/MLgenerator.svg)](https://GitHub.com/durgeshsamariya/MLgenerator/issues/)
&nbsp[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
"""

st.markdown("-----")

"""
Generate your machine learning starter code in five simple steps.

1. Select Task
2. Select Algorithm
3. Specify dataset and hyperparameters
4. Generate starter code
5. Download the code
"""

st.markdown("-----")


templates = {
    'Anomaly Detection': {
        'LOF': 'templates/Anomaly Detection/LOF',
        'iForest': 'templates/Anomaly Detection/iForest',
        'kNN': 'templates/Anomaly Detection/kNN'
    },

    'Classification': {
        'Logistic Regression': 'templates/Classification/Logistic Regression',
        'kNN': 'templates/Classification/kNN',
        'SVM': 'templates/Classification/SVM',
        'Random Forest': 'templates/Classification/Random Forest',
        'Decision Tree': 'templates/Classification/Decision Trees'
    },

    'Clustering': {
        'DBSCAN': 'templates/Clustering/DBSCAN',
        'K-Means': 'templates/Clustering/K-Means',
        'OPTICS': 'templates/Clustering/OPTICS',
        'BIRCH': 'templates/Clustering/BIRCH'
    }
}


with st.sidebar:

    st.write("## Choose Task")

    task = st.selectbox(
        "Task",
        list(templates.keys())
    )

    algorithm = st.selectbox(
        "Which Algorithm?",
        list(templates[task].keys())
    )

    template_path = templates[task][algorithm]

    # Anomaly Detection
    if task == "Anomaly Detection":

        if algorithm == "LOF":
            inputs = LOF_sidebar()

        elif algorithm == "iForest":
            inputs = iForest_sidebar()

        elif algorithm == "kNN":
            inputs = kNN_ad_sidebar()

    # Classification
    elif task == "Classification":

        if algorithm == "Logistic Regression":
            inputs = Logistic_Regression_sidebar()

        elif algorithm == "kNN":
            inputs = kNN_sidebar()

        elif algorithm == "SVM":
            inputs = SVM_sidebar()

        elif algorithm == "Random Forest":
            inputs = RF_sidebar()

        elif algorithm == "Decision Tree":
            inputs = Decision_Trees_sidebar()

    # Clustering
    elif task == "Clustering":

        if algorithm == "DBSCAN":
            inputs = DBSCAN_sidebar()

        elif algorithm == "K-Means":
            inputs = KMEANS_sidebar()

        elif algorithm == "OPTICS":
            inputs = OPTICS_sidebar()

        elif algorithm == "BIRCH":
            inputs = BIRCH_sidebar()


env = Environment(
    loader=FileSystemLoader(template_path),
    trim_blocks=True,
    lstrip_blocks=True
)

template = env.get_template("code-template.py.jinja")

code = template.render(
    header=header,
    **inputs
)

file_name = (
    task.replace(" ", "_")
    + "_"
    + algorithm.replace(" ", "_")
    + ".py"
)

download_button(code, file_name.lower())

st.code(code)