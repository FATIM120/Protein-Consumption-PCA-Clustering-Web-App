# Protein Consumption PCA & Clustering Web App

## Scientific Background
Protein consumption patterns provide valuable insights into dietary habits, nutritional health, and socio-economic differences between countries. Principal Component Analysis (PCA) is a powerful multivariate statistical method that reduces the dimensionality of complex datasets, revealing underlying structures and relationships. By combining PCA with clustering techniques, we can group countries based on similarities in their protein consumption profiles, facilitating comparative studies and policy analysis.

## Project Objectives
- Analyze and visualize patterns of protein consumption across multiple countries.
- Reduce data complexity to identify key dietary trends using PCA.
- Cluster countries with similar protein intake profiles using K-Means.
- Provide an interactive and reproducible framework for nutritional data analysis.


## Overview
This project provides:
- An interactive Streamlit web application for PCA and clustering.
- Two Jupyter notebooks for in-depth, step-by-step statistical analysis and visualization.

The main objectives are to explore patterns in dietary protein sources, visualize relationships between countries, and identify clusters with similar consumption profiles.


## Features
### Streamlit Web Application (`app1.py`)
- Upload your own Excel dataset (.xlsx or .xls) of protein consumption.
- Select numeric columns for PCA analysis.
- Standardize and visualize your data.
- Interactive PCA: select the number of principal components, view explained variance, scree plots, and cos2 representations.
- Visualize individuals and variables in PCA space.
- Perform K-Means clustering on PCA results and visualize clusters.
- Download clustering results as CSV.
- User-friendly interface with error handling and step-by-step guidance.

### Jupyter Notebooks
- **`acp_parallel_analysis.ipynb`**: In-depth PCA with parallel analysis and bootstrapping to assess factor retention. Includes randomization, confidence intervals for eigenvalues, and advanced visualizations.
- **`projet.ipynb`**: Step-by-step PCA including data exploration, visualization, KMO and Bartlett tests, eigenvalues, scree plots, and interactive visualizations. Suitable for educational and reproducible research purposes.


## Dataset
The provided example dataset (`protein_dataset.xlsx`) contains protein consumption data (in grams per person per day) for various food sources:
- RedMeat
- WhiteMeat
- Eggs
- Milk
- Fish
- Cereals
- Starch
- Nuts
- Fr_and_Veg (Fruits and Vegetables)

across 25 countries. You can replace this file with your own data, provided it follows a similar structure.


## Methodology
### 1. Data Exploration
- Compute summary statistics (mean, std, min, max, quartiles) for each variable.
- Visualize distributions and bar plots for each protein source by country.
- Generate a correlation matrix and visualize it as a heatmap.

### 2. Data Preprocessing
- Remove non-numeric columns (e.g., Country).
- Standardize (center and scale) all quantitative variables using `StandardScaler`.
- Check data suitability for PCA using:
  - **Bartlett’s Test of Sphericity** (tests if correlation matrix is an identity matrix)
  - **Kaiser-Meyer-Olkin (KMO) Test** (measures sampling adequacy)

### 3. Principal Component Analysis (PCA)
- Apply PCA to standardized data.
- Extract eigenvalues, eigenvectors, and principal components.
- Visualize explained variance and cumulative variance (scree plot).
- Analyze cos2 (quality of representation) for both individuals and variables.
- Project countries and variables onto principal component axes for interpretation.

### 4. Clustering
- Apply K-Means clustering to the PCA-reduced data.
- Select the number of clusters interactively.
- Visualize clusters in the PCA space and analyze cluster composition.

### 5. Validation & Advanced Analysis
- **Parallel Analysis**: Compare observed eigenvalues to those from randomized data to determine the number of significant components.
- **Bootstrapping**: Assess stability of eigenvalues and component structure.
- Interpretation of statistical tests (Bartlett, KMO) and their impact on analysis reliability.

### 6. Interpretation
- Discuss the meaning of principal components (e.g., which variables contribute most).
- Interpret clusters: what dietary patterns do they represent?
- Draw conclusions about similarities and differences between countries.


## Requirements
- Python 3.8+
- Streamlit
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn
- plotly (for interactive notebook plots)
- pingouin (for statistical tests)
- factor_analyzer (for KMO)

**Install dependencies:**
```bash
pip install streamlit pandas numpy scikit-learn matplotlib seaborn plotly pingouin factor_analyzer
```


## Usage
### 1. Web Application
```bash
streamlit run app1.py
```
- Open the provided local URL in your browser.
- Upload your dataset and follow the interactive steps:
  - Select columns for PCA
  - Choose number of principal components
  - Visualize results and download clustering output
- Troubleshooting: If you encounter errors, check that your Excel file is correctly formatted and contains only numeric columns for analysis.

### 2. Notebooks
Open `acp_parallel_analysis.ipynb` or `projet.ipynb` in Jupyter Notebook or JupyterLab and run the cells step by step. Each notebook is annotated with comments and explanations for reproducibility and learning.

**Example analysis steps in the notebook:**
- Load and describe the dataset
- Visualize distributions and correlations
- Standardize data
- Run PCA and interpret outputs
- Perform clustering and visualize results
- Validate with statistical tests and advanced methods

## File Structure
- `app1.py` — Streamlit web app for PCA & clustering
- `acp_parallel_analysis.ipynb` — Advanced PCA with parallel analysis and bootstrapping
- `projet.ipynb` — Step-by-step PCA, clustering, and statistical validation
- `protein_dataset.xlsx` — Example dataset (replaceable)
- `ACP.pptx`, `Projet_ACP.pptx` — Project presentations

## Contact
For any questions, bug reports, or requests for further information, please contact:

**Fatima Zohra Kajjout**  
Email: fatimazohrakajjout@gmail.com

---

## Acknowledgements
- Developed as part of an academic project on multivariate statistics and data science.
- Built with open-source Python libraries and inspired by best practices in statistical learning.

## License
This project is for educational and research purposes. Please cite appropriately if you use or adapt this work.
