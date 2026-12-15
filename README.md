# ICS5110 – Applied Machine Learning

### Group 18 | Academic Year 2026/27

**University of Malta**  
Faculty of Information and Communication Technology  
Department of Artificial Intelligence

## Project Overview

This repository contains our group project for the Applied Machine Learning (ICS5110) study unit.

For this project, we are working with the World Values Survey (WVS) Wave 7 dataset (2017–2022) to investigate whether people's financial circumstances or their perceptions of corruption are better predictors of public confidence in government across countries with different economic backgrounds.

Our aim is to compare the models fairly, understand their strengths and weaknesses, and investigate the predictive power of different groups of variables.

We will also develop an interactive dashboard where users can explore the data, compare models and interact with the results.

## Research Topic

- **Selected topic:** Predicting Public Confidence in Government Using Financial Circumstances and Perceived Corruption.
- **Research question:** To what extent do financial circumstances and perceived corruption predict public confidence in government, and how does their predictive power differ across countries with different income levels?
- **Target variable:** Q71 – Confidence in Government (Binary Classification).
  - 0: High confidence
  - 1: Low confidence
- **Dataset:** [World Values Survey Wave 7 (2017–2022)](https://www.worldvaluessurvey.org/)
- **Selected countries:** Canada, Germany, Malaysia, Kenya, Ethiopia and Zimbabwe.
- **Number of selected predictors:** 15, covering financial circumstances, perceived corruption, demographics and other control variables.
- **Machine learning approach:** Supervised Learning – Binary Classification.

## Group Members

| Name | ML Technique |
| --- | --- |
| Elmuntserbalah Taher | Multi-Layer Perceptron (MLP) |
| Elisa Spiteri | Logistic Regression (LR) |
| Natalya Stivala | Gradient Boosting (GB) |
| Liam Jake Vella | Support Vector Machine (SVM) |
| Maya Bonnici | Random Forest (RF) |

## Project Objectives

- Explore the dataset and select relevant predictors through statistical analysis.
- Investigate missing values, variance, Spearman correlation, Chi-square association, Mutual Information and redundancy between predictors.
- Clean and prepare the data for machine learning (Preprocessing phase).
- Implement one machine learning technique per group member (5 techniques in total).
- Use shared configuration, data loading and evaluation modules to ensure experimental consistency.
- Compare all models using the same dataset, train-test split and evaluation metrics.
- Investigate whether financial circumstances or perceived corruption provide greater predictive power.
- Compare model performance across countries with different economic backgrounds.
- Understand model performance, prediction confidence, decision thresholds and the cost of incorrect predictions.
- Build an interactive dashboard to present and explore our findings.
- Document and justify the decisions made throughout the project, including how generative AI was used.

## Technologies and Tools

The tools we are currently using or considering for this project are:

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

Additional tools may be introduced as the project progresses.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/Montaser-Taher/ICS5110_2026_Group18.git
cd ICS5110_2026_Group18
```

Install the required dependencies:

```bash
pip install -r 03_code/requirements.txt
```

The dataset is not included in the repository and can be obtained from the official [World Values Survey website](https://www.worldvaluessurvey.org/).


## Interactive Dashboard

The dashboard will allow users to explore the dataset, compare model performance, investigate country-level results, adjust decision thresholds and better understand the predictions.

It will also present comparisons between financial circumstances and perceived corruption to help answer our main research question.

**Live URL:** https://ics51102026group18-5mltechforprediction.streamlit.app/

## Important Dates

| Milestone | Date |
| --- | --- |
| Dataset checkpoint | 8 December 2026 |
| Final submission | 11 January 2027 |

## Academic Integrity

Throughout the project, we will keep track of the resources, external code and AI tools we use. These will be referenced and documented in our report and Generative AI Journal.

All group members are responsible for understanding, validating and documenting their implementations and experimental decisions.



This repository serves as a shared workspace for Group 18, where we can collaborate, share our progress and keep everything organised throughout the assignment.
