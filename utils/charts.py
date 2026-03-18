import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def create_bar_chart(df, col, theme="dark"):
    """Create a colorful bar chart for categorical data."""
    counts = df[col].value_counts().reset_index()
    counts.columns = [col, 'Count']
    
    fig = px.bar(
        counts, x=col, y='Count',
        color='Count',
        color_continuous_scale=px.colors.sequential.YlOrBr,
        template="plotly_dark" if theme == "dark" else "plotly_white"
    )
    fig.update_layout(
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(family="Inter, sans-serif")
    )
    return fig

def create_histogram(df, col, theme="dark"):
    """Create a histogram for numeric distribution."""
    fig = px.histogram(
        df, x=col,
        color_discrete_sequence=['#c9a84c'],
        template="plotly_dark" if theme == "dark" else "plotly_white",
        nbins=30
    )
    fig.update_layout(
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(family="Inter, sans-serif")
    )
    return fig

def create_scatter_plot(df, x_col, y_col, theme="dark"):
    """Create a scatter plot for relationship analysis."""
    fig = px.scatter(
        df, x=x_col, y=y_col,
        color_discrete_sequence=['#c9a84c'],
        template="plotly_dark" if theme == "dark" else "plotly_white"
    )
    fig.update_layout(
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(family="Inter, sans-serif")
    )
    return fig

def create_correlation_heatmap(df, theme="dark"):
    """Create a heatmap for numeric correlations."""
    numeric_df = df.select_dtypes(include=['number'])
    if numeric_df.empty:
        return None
    
    corr = numeric_df.corr()
    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale='RdBu_r',
        template="plotly_dark" if theme == "dark" else "plotly_white"
    )
    fig.update_layout(
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(family="Inter, sans-serif")
    )
    return fig

def create_box_plot(df, col, theme="dark"):
    """Create a box plot for outlier detection."""
    fig = px.box(
        df, y=col,
        color_discrete_sequence=['#c9a84c'],
        template="plotly_dark" if theme == "dark" else "plotly_white"
    )
    fig.update_layout(
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(family="Inter, sans-serif")
    )
    return fig
