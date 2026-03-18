import pandas as pd
import numpy as np

def get_basic_metrics(df):
    """Calculate basic metrics for the dataset."""
    metrics = {
        "rows": len(df),
        "cols": len(df.columns),
        "missing_values": df.isnull().sum().sum(),
        "numeric_cols": len(df.select_dtypes(include=['number']).columns),
        "categorical_cols": len(df.select_dtypes(include=['object', 'category']).columns),
    }
    return metrics

def get_statistical_insights(df):
    """Generate statistical insights for numeric columns."""
    numeric_df = df.select_dtypes(include=['number'])
    insights = []
    
    if numeric_df.empty:
        return ["No numeric data available for statistical insights."]
    
    for col in numeric_df.columns:
        desc = numeric_df[col].describe()
        insights.append({
            "column": col,
            "mean": round(desc['mean'], 2),
            "median": round(numeric_df[col].median(), 2),
            "std": round(desc['std'], 2),
            "min": desc['min'],
            "max": desc['max']
        })
    return insights

def detect_outliers(df, col):
    """Detect outliers using the IQR method."""
    if not pd.api.types.is_numeric_dtype(df[col]):
        return None
    
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    return outliers

def get_correlations(df):
    """Identify strong correlations in the dataset."""
    numeric_df = df.select_dtypes(include=['number'])
    if numeric_df.empty or len(numeric_df.columns) < 2:
        return []
    
    corr_matrix = numeric_df.corr().stack().reset_index()
    corr_matrix.columns = ['V1', 'V2', 'Correlation']
    corr_matrix = corr_matrix[corr_matrix['V1'] != corr_matrix['V2']]
    
    # Filter for strong correlations
    strong_corr = corr_matrix[corr_matrix['Correlation'].abs() > 0.7].sort_values(by='Correlation', ascending=False)
    
    results = []
    for _, row in strong_corr.iterrows():
        results.append(f"Strong relationship between **{row['V1']}** and **{row['V2']}** (Correlation: {row['Correlation']:.2f})")
    
    return list(set(results)) # Remove duplicates (A-B and B-A)
