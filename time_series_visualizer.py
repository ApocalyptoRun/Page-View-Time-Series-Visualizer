import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#import
df = pd.read_csv("fcc-forum-pageviews.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.set_index('date')

#clean
low = df['value'].quantile(0.025)
high = df['value'].quantile(0.975)
df = df.loc[(df['value'] >= low) & (df['value'] <= high)]

month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
               'November', 'December']


def draw_line_plot():
    plt.figure(figsize=(15, 5))

    plt.plot(df.index, df['value'])

    plt.title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    plt.xlabel("Date")
    plt.ylabel("Page Views")

    plt.ticklabel_format(axis='y', style='plain')

    #plt.savefig("line_plot.png")
    plt.show()


def draw_bar_plot():
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month_name()

    # Group by year and month, calculate the mean of 'value'
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().reset_index(name="Average Page Views")

    df_bar = df_bar.pivot(index='year', columns='month', values='Average Page Views')

    df_bar = df_bar.reindex(columns=month_order)

    df_bar = df_bar.fillna(0)

    df_bar.plot(kind="bar", figsize=(20,6))

    plt.title("Average Page Views per Month by Year")
    plt.xlabel("Year")
    plt.ylabel("Average Page Views")
    plt.legend(title="Month")

    # plt.savefig("bar_plot.png")
    plt.show()


def draw_box_plot():
    df_box = df.copy()
    df_box["year"] = df_box.index.year
    df_box["month"] = df_box.index.month_name()

    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1, 2, figsize=(32, 10), dpi=100)

    # Yearly boxplot
    sns.boxplot(data=df_box, x="year", y="value", ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Monthly boxplot
    sns.boxplot(data=df_box, x="month", y="value", order=month_order, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    #fig.savefig('box_plot.png')
    plt.show()
    return fig