import streamlit as st

def show_projects():
    st.title("🚀 Projects")

    st.subheader("1. ML Interview Assistant (RAG-based AI Chatbot)")

    st.write("""
    - Built a Retrieval-Augmented Generation system using Gemini 2.5 Flash and ChromaDB, reducing model
    hallucinations and providing accurate, source-backed answers for 50+ core ML concepts.
    - Developed a FastAPI backend with asynchronous endpoints and integrated Sentence Transformers to perform
    vector-based similarity searches, ensuring low-latency retrieval of relevant interview context.
    - Implemented custom recursive character chunking and metadata filtering strategies, improving the relevance of
      retrieved documents by 25% for complex technical queries.

    """)

    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Machine_Learning_Preparation_AI/tree/master/chatBot)")

    st.divider()

    st.subheader("2. Final Predicting Car-s Ex-Showroom Price ML project")

    st.write("""
    - Developed a comprehensive ML pipeline for a 140-column dataset, implementing custom imputation
      (Manufacturer-based) and string cleaning to convert raw car specs into numerical data.
    - Performed EDA and used Variance Inflation Factor (VIF) and SelectKBest to identify top predictors like Engine
    Displacement, Mileage, and Fuel Capacity.
    - Evaluated multiple algorithms including Linear Regression, Random Forest, and XGBoost, achieving a top
      R-squared score of 0.97+ through robust scaling and optimization.
    """)

    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Final_Predicting_Car-s_Ex-Showroom-Price-ML-project)")

    st.divider()

    st.subheader("3. Road Accident Dashboard Excel")

    st.write("""
    - Developed an interactive Excel dashboard to analyze and compare road accident data for 2021 and 2022, summarizing 417,883 
    total casualties using Pivot Tables, Charts, and Slicers.

    - Performed end-to-end data analysis including data cleaning, processing, and visualization to
    identify trends in accident severity, vehicle type, road type, surface conditions, and day/night distribution.

    - Generated actionable insights highlighting higher accident rates in urban areas, single-carriageway
    roads, and dry surfaces, with detailed monthly trend comparisons between 2021 and 2022.
    """)

    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Road_Accident_Dashboard_Excel)")

    st.divider()

    st.subheader("4. Swiggy Dashboard(using Excel)")

    st.write("""
    - Built an interactive Excel dashboard using Pivot Tables, Pivot Charts, and Slicers to analyze Swiggy sales
       performance.
    - Performed data cleaning, transformation, and KPI analysis to track total sales, orders, and category-wise trends.
    - Delivered actionable business insights through dynamic visualizations for city, cuisine, and time-based analysis.
             """)
    
    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Swiggy_dashboard_using_excel)")
    
    st.divider()

    st.subheader("5. Flight Fare Prediction")

    st.write("""
    - Built a machine learning regression model to predict flight ticket prices using 10,683 records, applying 
    algorithms like Linear Regression, Decision Tree, and Random Forest.

    - Performed data preprocessing and feature engineering, including handling missing values, extracting
    features from date/time columns, encoding categorical variables, and conducting exploratory data analysis (EDA).

    - Evaluated model performance using R², MAE, MSE, and RMSE, identifying key factors such as airline, 
    total stops, duration, and route that significantly impact flight pricing. 
    """)
    
    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Flight_Fare_Prediction_Main)")
    
    st.divider()

    st.subheader("6. Data Cleaning using SQL")

    st.write("""
    - Performed end-to-end data cleaning using SQL, including removal of duplicates (CTE & ROW_NUMBER), 
    handling null values, correcting negative quantities, and validating inconsistent records.

    - Applied advanced SQL functions such as PERCENTILE_CONT, STRING_AGG, TRY_CONVERT, window functions,
    and dynamic SQL to treat missing values and standardize data formats.

    - Improved data quality and consistency by fixing invalid dates, normalizing categorical values 
    (payment method, delivery status), correcting email formats, recalculating total amounts, and optimizing data types for accurate analysis.
    """)
    
    st.markdown("🔗 [GitHub Repository](https://github.com/Sandhyasahani190/Data-_Cleaning_sql_Main)")
    
    
    