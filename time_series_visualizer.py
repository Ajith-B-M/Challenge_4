# Import the required librsries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOad the data using pandas
url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/main/fcc-forum-pageviews.csv"
data = pd.read_csv(url)


data['date'] = pd.to_datetime(data['date'])
data.set_index('date', inplace=True)

#cleaning the data
low = data["value"].quantile(0.025)
high = data["value"].quantile(0.975)
data = data[(data["value"] >= low) & (data["value"] <= high)]


def draw_line_plot():
    fig, ax = plt.subplots(figsize = (15,5))
    ax.plot(data.index , data["value"], color = "blue" )
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.savefig("line_plot.png")
    return fig

def draw_bar_plot():
    bar_data = data.copy()
    bar_data["year"] = bar_data.index.year
    bar_data["month"] = bar_data.index.month

    bar_data = bar_data.groupby(["year","month"])["value"].mean().unstack()
    print(bar_data)

    # Plot using Pandas
    fig = bar_data.plot(kind='bar', figsize=(12,8)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(
        title="Months",
        labels=[
            "January","February","March","April","May","June",
            "July","August","September","October","November","December"
        ]
    )
    fig.savefig("bar_plot.png")
    return fig

def draw_box_plot ():
    box_data = data.copy()
    box_data.reset_index(inplace=True)  

    box_data['year'] = box_data['date'].dt.year
    box_data['month'] = box_data['date'].dt.strftime('%b')
    box_data['month_num'] = box_data['date'].dt.month

    box_data =box_data.sort_values('month_num')

    print(box_data)
    fig, ax = plt.subplots(1,2, figsize = (10,5))

    sns.boxplot(x='year', y='value', data=box_data, ax=ax[0])
    ax[0].set_title('Year-wise Box Plot (Trend)')
    ax[0].set_xlabel('Year')
    ax[0].set_ylabel('Page Views')

    sns.boxplot(x='month', y='value', data=box_data, ax=ax[1])
    ax[1].set_title('Year-wise Box Plot (Trend)')
    ax[1].set_xlabel('Month')
    ax[1].set_ylabel('Page Views')

    fig.savefig("box_plot.png")
    return fig


