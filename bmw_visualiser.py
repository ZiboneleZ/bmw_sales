import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('bmw_global_sales_dataset.csv')

def units_sold_per_model(df):
    plt.figure(figsize=(12.5, 6.5))
    u_sold_per_model = df.groupby('model')['units_sold'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(u_sold_per_model, x='model', y='units_sold', hue='model', palette='viridis')
    plt.title('Units Sold Per Model')
    plt.savefig('outputs/units_sold_per_model.png')
    print('Units Sold (PNG) file saved successfully.')

def revenue_per_model(df):
    plt.figure(figsize=(12.5, 6.5))
    r_per_model = df.groupby('model')['price_usd'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(r_per_model, x='model', y='price_usd', hue='model', palette='crest', legend=False)
    plt.title('Revenue Per Model')
    plt.ylabel('Revenue ($)')
    plt.savefig('outputs/revenue_per_model.png')
    print('Revenue Per Model (PNG) file saved successfully.')

def units_sold_per_engine(df):
    plt.figure(figsize=(12.5, 6.5))
    u_sold_per_engine = df.groupby('engine_type')['units_sold'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(u_sold_per_engine, x='engine_type', y='units_sold', hue='engine_type', palette='crest')
    plt.title('Units Sold Per Engine Type')
    plt.savefig('outputs/units_sold_per_engine_type.png')
    print('Units Per Engine Type (PNG) saved successfully.')

def revenue_per_country(df):
    plt.figure(figsize=(12.5, 6.5))
    r_per_country = df.groupby('country')['price_usd'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(r_per_country, x='country', y='price_usd', hue='country', legend=False)
    plt.title('Revenue Per Country')
    plt.xlabel('Country')
    plt.ylabel('Revenue ($)')
    plt.savefig('outputs/revenue_per_country.png')
    print('Revenue Per Country (PNG) file saved successfully.')

def sales_by_year(df):
    plt.figure(figsize=(12.5, 6.5))
    revenue_per_year = df.groupby('year')['price_usd'].sum().sort_values(ascending=False).reset_index()
    sns.lineplot(revenue_per_year, x='year', y='price_usd', marker='o', color='green')
    plt.title('Revenue Per Year')
    plt.xlabel('Years')
    plt.ylabel('Revenue ($)')
    plt.savefig('outputs/revenue_per_year.png')
    print('Revenue Per Year (PNG) file saved successfully.')

units_sold_per_model(df)
revenue_per_model(df)
units_sold_per_engine(df)
revenue_per_country(df)
sales_by_year(df)
