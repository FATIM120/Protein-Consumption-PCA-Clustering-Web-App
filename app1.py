import streamlit as st
import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Analyse en Composantes Principales (ACP)", layout="wide")


st.title("Analyse en Composantes Principales (ACP) et Clustering")


st.header("1. Charger le dataset")
uploaded_file = st.file_uploader("Téléchargez un fichier Excel (.xlsx ou .xls) contenant vos données", type=["xlsx", "xls"])

if uploaded_file is not None:
    try:
      
        df = pd.read_excel(uploaded_file)
        st.write("**Aperçu des données chargées :**")
        st.dataframe(df)

        if len(df.columns) < 2:
            st.error("Le fichier doit contenir au moins deux colonnes.")
        else:
          
            st.header("2. Sélection des colonnes pour l'ACP")
            columns = st.multiselect(
                "Sélectionnez les colonnes numériques à inclure dans l'ACP :",
                options=df.columns.tolist(),
                default=df.columns.tolist()[1:]  
            )

            if len(columns) == 0:
                st.error("Veuillez sélectionner au moins une colonne pour continuer.")
            else:
                
                st.header("3. Préparation des données")
                data = df[columns]
                scaler = StandardScaler()
                data_scaled = scaler.fit_transform(data)
                st.write("**Données standardisées :**")
                st.dataframe(pd.DataFrame(data_scaled, columns=columns))

                
                st.header("4. Analyse en Composantes Principales (ACP)")
                n_components = st.slider(
                    "Sélectionnez le nombre de composantes principales :",
                    1, min(len(columns), 10), 2
                )
                pca = PCA(n_components=n_components)
                data_pca = pca.fit_transform(data_scaled)

                
                explained_variance = pca.explained_variance_ratio_
                st.write("**Variance expliquée par chaque composante principale :**")
                st.bar_chart(explained_variance)

                st.write("**Variance expliquée cumulée :**")
                st.line_chart(np.cumsum(explained_variance))
                
                if n_components >= 2:
                    df_pca = pd.DataFrame(data_pca, columns=[f"PC{i+1}" for i in range(n_components)])
                    if "Country" in df.columns:
                         df_pca["Country"] = df["Country"]
                    
                    cos2 = data_pca**2
                    for j in range(n_components):
                        cos2[:,j] = cos2[:,j] / np.sum(cos2,axis=1)
                    
                    df_cos2 = pd.DataFrame(cos2, columns=[f"Cos2 PC{i+1}" for i in range(n_components)])

                    st.header("Qualité de la représentation des individus (Cos2)")
                    for i in range(n_components):
                        fig, ax = plt.subplots()
                        ax.bar(range(len(df_cos2[f"Cos2 PC{i+1}"])), df_cos2[f"Cos2 PC{i+1}"])
                        ax.set_xlabel("Individus")
                        ax.set_ylabel(f"Cos2 PC{i+1}")
                        st.pyplot(fig)
                    
                    var_cos2 = pca.components_**2
                    for i in range(n_components):
                        var_cos2[i] = var_cos2[i] / np.sum(pca.components_**2,axis=0)
                        
                    df_var_cos2 = pd.DataFrame(var_cos2, index=[f"PC{i+1}" for i in range(n_components)],columns=columns).transpose()

                    st.header("Qualité de la représentation des variables (Cos2)")
                    for i in range(n_components):
                         fig, ax = plt.subplots(figsize=(10, 6))
                         sns.barplot(x=df_var_cos2.index, y=df_var_cos2[f"PC{i+1}"], ax=ax)
                         ax.set_ylabel(f"Cos2 PC{i+1}")
                         ax.set_xlabel("Variables")
                         plt.xticks(rotation=45)
                         st.pyplot(fig)
                
                    contrib = pd.DataFrame(pca.components_**2, columns=columns).transpose()
                    for j in range(n_components):
                         contrib[j] = contrib[j] / np.sum(pca.explained_variance_[j])
                    
                    st.header("Contribution des Variables aux Composantes Principales")
                    for i in range(n_components):
                        fig, ax = plt.subplots(figsize=(10, 6))
                        sns.barplot(x=contrib.index, y=contrib[i], ax=ax)
                        ax.set_ylabel(f"Contribution à PC{i+1}")
                        ax.set_xlabel("Variables")
                        plt.xticks(rotation=45)
                        st.pyplot(fig)

                    st.header("5. Visualisation des résultats")
                    fig, ax = plt.subplots(figsize=(10, 6))
                    scatter = sns.scatterplot(
                        data=df_pca, x="PC1", y="PC2",
                        hue="Country" if "Country" in df.columns else None,
                        palette="tab10", ax=ax
                    )
                    plt.title("Projection sur les deux premières composantes principales")
                    
                    
                    if "Country" in df.columns:
                        ax.legend(loc='center left', bbox_to_anchor=(1, 0.5))
                    st.pyplot(fig)
                    

              
                st.header("6. Clustering avec K-Means")
                k = st.slider("Sélectionnez le nombre de clusters :", 2, 10, 3)
                kmeans = KMeans(n_clusters=k, random_state=42,n_init=10)
                clusters = kmeans.fit_predict(data_pca)
                df_pca["Cluster"] = clusters

                st.write("**Résultats du clustering :**")
                st.dataframe(df_pca)

                
                fig, ax = plt.subplots(figsize=(10, 6))
                scatter = sns.scatterplot(data=df_pca, x="PC1", y="PC2", hue="Cluster", palette="viridis", ax=ax)
                plt.title(f"Clustering K-Means avec {k} clusters")

                ax.legend(loc='center left', bbox_to_anchor=(1, 0.5))
                st.pyplot(fig)

                
                st.header("7. Télécharger les résultats")
                csv = df_pca.to_csv(index=False).encode("utf-8")
                st.download_button("Téléchargez les résultats (CSV)", csv, "resultats_clustering.csv", "text/csv")

    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier : {e}")
else:
    st.write("**Veuillez télécharger un fichier Excel pour commencer.**")