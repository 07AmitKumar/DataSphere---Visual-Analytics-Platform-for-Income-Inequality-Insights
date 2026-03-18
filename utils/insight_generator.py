import pandas as pd
import numpy as np

def generate_automated_insights(df):
    """
    Analyzes the dataframe and returns a dictionary of human-readable insights 
    grouped by category.
    """
    insights = {
        "overview": [],
        "statistical": [],
        "distribution": [],
        "correlation": [],
        "outliers": [],
        "quality": []
    }

    if df is None or df.empty:
        return insights

    # 1. Dataset Overview Insights
    num_rows, num_cols = df.shape
    num_numeric = len(df.select_dtypes(include=[np.number]).columns)
    num_categorical = len(df.select_dtypes(include=['object', 'category']).columns)
    missing_pct = (df.isnull().sum().sum() / df.size) * 100 if df.size > 0 else 0

    insights["overview"].append(f"• The dataset contains **{num_rows:,}** rows and **{num_cols}** columns.")
    insights["overview"].append(f"• It includes **{num_numeric}** numeric columns and **{num_categorical}** categorical columns.")
    insights["overview"].append(f"• Approximately **{missing_pct:.1f}%** of the total data cells are missing.")
    
    missing_by_col = df.isnull().sum()
    if missing_by_col.max() > 0:
        max_missing_col = missing_by_col.idxmax()
        insights["overview"].append(f"• The column with the most missing values is **'{max_missing_col}'**.")

    # 2. Statistical Insights
    numeric_df = df.select_dtypes(include=[np.number])
    if not numeric_df.empty:
        for col in numeric_df.columns[:5]: # Limit to first 5 for readability
            col_mean = numeric_df[col].mean()
            col_max = numeric_df[col].max()
            col_std = numeric_df[col].std()
            
            insights["statistical"].append(f"• **{col}**: Average value is **{col_mean:,.2f}**, with a maximum of **{col_max:,.2f}**.")
            
            if col_std > col_mean:
                insights["statistical"].append(f"  └─ Note: High variance detected in '{col}', indicating a wide spread of data.")

    # 3. Distribution Insights
    if not numeric_df.empty:
        for col in numeric_df.columns[:5]:
            skew = numeric_df[col].skew()
            if abs(skew) > 1:
                skew_type = "right-skewed" if skew > 0 else "left-skewed"
                insights["distribution"].append(f"• **{col}**: Data is significantly **{skew_type}** ({skew:.2f}). Most values are clustered on one side.")
            else:
                insights["distribution"].append(f"• **{col}**: Data follows a relatively **normal/symmetric** distribution.")

    # 4. Outlier Detection (IQR Method)
    if not numeric_df.empty:
        for col in numeric_df.columns[:5]:
            Q1 = numeric_df[col].quantile(0.25)
            Q3 = numeric_df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = numeric_df[(numeric_df[col] < lower_bound) | (numeric_df[col] > upper_bound)]
            if not outliers.empty:
                insights["outliers"].append(f"• **{len(outliers)} potential outliers** detected in **'{col}'**. These values are significantly different from the majority.")

    # 5. Correlation Insights
    if len(numeric_df.columns) >= 2:
        corr_matrix = numeric_df.corr().stack().reset_index()
        corr_matrix.columns = ['V1', 'V2', 'Corr']
        corr_matrix = corr_matrix[corr_matrix['V1'] != corr_matrix['V2']]
        
        if not corr_matrix.empty:
            strongest = corr_matrix.loc[corr_matrix['Corr'].abs().idxmax()]
            type_corr = "positive" if strongest['Corr'] > 0 else "negative"
            strength = "strong" if abs(strongest['Corr']) > 0.7 else "moderate" if abs(strongest['Corr']) > 0.4 else "weak"
            
            insights["correlation"].append(f"• **{strongest['V1']}** and **{strongest['V2']}** show the strongest link, with a **{strength} {type_corr} correlation** ({strongest['Corr']:.2f}).")

    # 6. Data Quality Insights
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        insights["quality"].append(f"• ⚠️ **{duplicates} duplicate rows** detected in the dataset.")
    else:
        insights["quality"].append("• ✅ No duplicate rows found.")

    invalid_types = []
    for col in df.columns:
        if df[col].dtype == 'object':
            # Check if it looks like it should be numeric
            try:
                pd.to_numeric(df[col].dropna().head(10))
                invalid_types.append(col)
            except:
                pass
    
    if invalid_types:
        insights["quality"].append(f"• Check columns: **{', '.join(invalid_types)}**. They are stored as text but appear to contain numbers.")

    return insights
