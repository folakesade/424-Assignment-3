# Assignment 4: Coffee Shop Activity Explorer

**Folake Oluewu**  
CS 424 – Visualization & Visual Analytics  
Fall 2026

## Project Overview

Throughout this semester, my project focused on observing and comparing customer activity across three Chicago coffee shops: Philz Coffee, Cafe 53, and Afro Joe's Coffee & Tea. I wanted to better understand how customer activity changes throughout the day, how frequently people use coffee shops as workspaces, and how customer activity relates to seating availability.

For my final assignment, I developed an integrated visual analytics dashboard that allows users to explore these questions through multiple connected visualizations.

## Task 1: Final Visual Analytics Interface

### Implementation

The Coffee Shop Activity Explorer was developed using Python, Pandas, Plotly, and Dash. The dataset contains 54 observations, with 18 observations collected at each coffee shop.

The dashboard contains four main visualizations:

- An interactive heatmap showing average activity across coffee shops and time periods.
- A grouped bar chart for comparing activity between locations.
- A scatter plot showing the relationship between customer activity and available seating.
- An interactive threshold analysis showing how frequently each location reaches a selected visitor count.

The dashboard also includes summary cards displaying the number of observations, number of coffee shops, average visitor count, and average available seats.

### Coordinated Interactions

The dashboard allows users to filter observations by coffee shop and time of day. These filters update the visualizations together, allowing users to investigate specific subsets of the data without having to interact with each chart independently.

Users can also change the activity metric between people counted, people working, available seats, and people in line. The heatmap and grouped bar chart update accordingly.

Hovering over visual elements provides additional information, including numerical values, observation dates, and sample sizes where applicable. A reset button allows users to return to the original filter settings.

### New Functionality

Unlike the previous assignments, the final interface combines multiple visualizations into one analytical environment. The seating scatter plot allows users to investigate the relationship between two numerical variables, while the adjustable threshold analysis allows users to explore different definitions of high customer activity.

### Design Refinement

Two design improvements address limitations of the previous static and interactive heatmap approaches.

First, the dashboard uses a consistent heatmap color scale when filtering within the same metric. This prevents the meaning of colors from changing as users explore different subsets of the data.

Second, I added a reset button and a complementary grouped bar chart. These features help users recover the original context and make more precise comparisons between coffee shops and time periods.

These refinements address potential interaction and comparison difficulties identified during the earlier design process. Verified participant feedback should be documented separately before attributing these changes to the user study.

## Task 2: Data Investigation and Findings

### Finding 1: Customer Activity Changes by Location and Time

**Analytical question**

How does customer activity vary across coffee shops throughout the day?

**Analytical process**

Using the heatmap and grouped bar chart, I compared average visitor counts across the morning, afternoon, and evening periods. The dashboard allows these periods to be filtered individually or compared simultaneously.

**Results**

| Coffee Shop | Morning Average | Afternoon Average | Evening Average |
|---|---:|---:|---:|
| Afro Joe's Coffee & Tea | 12.00 | 10.33 | N/A |
| Cafe 53 | 4.90 | 6.83 | 2.50 |
| Philz Coffee | 10.42 | 13.00 | N/A |

Afro Joe's had the highest average morning activity, with 12 visitors. Philz Coffee had the highest average afternoon activity, with 13 visitors.

Afro Joe's experienced a decrease of approximately 1.67 visitors between the morning and afternoon, while Philz experienced an increase of approximately 2.58 visitors.

Cafe 53 had lower average visitor counts than both other locations during the morning and afternoon.

**Interpretation and limitations**

These findings suggest that customer activity patterns differ between locations. A coffee shop that is busier in the morning is not necessarily the busiest in the afternoon.

However, the observations were not evenly distributed across all time periods. Afro Joe's and Philz each had 12 morning and six afternoon observations. Cafe 53 had 10 morning, six afternoon, and two evening observations.

Therefore, evening activity cannot be reliably compared across all three locations.

### Finding 2: Working and Studying Activity Differs Across Locations

**Analytical question**

Which coffee shops are most frequently used for working or studying?

**Analytical process**

I selected the People Working metric and compared average working counts across the three locations. I also calculated the overall mean working count for each coffee shop.

**Results**

| Coffee Shop | Average People Working |
|---|---:|
| Philz Coffee | 6.56 |
| Afro Joe's Coffee & Tea | 6.44 |
| Cafe 53 | 1.06 |

Philz Coffee and Afro Joe's had similar average working counts, while Cafe 53 had substantially fewer people recorded as working.

Philz averaged approximately 5.50 more people working than Cafe 53.

**Interpretation and limitations**

The observations suggest that Philz and Afro Joe's were more frequently used as workspaces during the sampled periods.

However, two observations contained more people working than total people counted. These values were retained as originally recorded, so the working-count results should be interpreted cautiously.

Additionally, the dataset does not explain why customers choose particular coffee shops for working. Factors such as Wi-Fi availability, atmosphere, seating comfort, and location were not directly measured.

### Finding 3: Customer Activity and Seating Availability

**Analytical question**

Does seating availability decrease as customer activity increases?

**Analytical process**

I used the scatter plot to examine the relationship between people counted and available seats. Each point represents an individual observation. I also calculated the Pearson correlation coefficient and compared seating availability across locations.

**Results**

| Coffee Shop | Average Available Seats | Minimum | Maximum |
|---|---:|---:|---:|
| Afro Joe's Coffee & Tea | 8.83 | 2 | 17 |
| Cafe 53 | 5.28 | 2 | 8 |
| Philz Coffee | 7.72 | 1 | 18 |

The Pearson correlation between people counted and available seats was **-0.348**.

This indicates a modest negative relationship between customer activity and seating availability.

Afro Joe's had the highest average number of available seats, while Cafe 53 had the lowest.

Interestingly, Cafe 53 had lower visitor counts but also fewer available seats. This demonstrates that lower customer activity does not necessarily mean that more seating is available.

**Interpretation and limitations**

As customer activity increases, available seating generally decreases. However, the relationship is not strong enough to predict seating availability using visitor counts alone.

Differences in shop size, seating arrangements, and customer behavior may influence this relationship.

Because the dataset records available seats rather than total seating capacity, it cannot establish the actual percentage of seats occupied. The pooled correlation also does not establish that the same relationship exists independently within every coffee shop.

### Unresolved Analytical Question

One question that the dataset cannot adequately answer is why customers prefer particular coffee shops for working or studying.

Although working counts differ between locations, the dataset does not include customer motivations, satisfaction, Wi-Fi quality, noise levels, or seating preferences.

Additional surveys or interviews would be necessary to investigate these factors.

## Task 3: Project Evolution

### Assignment 1: Data Collection and Initial Questions

My project began with observing activity across three coffee shops. I initially collected 27 observations and focused on customer counts, available seating, working activity, and people waiting in line.

The initial goal was to understand how coffee shop activity differed between locations and throughout the day.

### Assignment 2: Exploring and Building Visualizations

I expanded the dataset to 54 observations, with 18 observations per location.

During this assignment, I explored different visualization approaches to better understand the collected data. Comparing activity across both location and time became an important part of the analysis.

This stage helped establish the foundation for the final heatmap and comparative visualizations.

### Assignment 3: Visualization Evaluation

Assignment 3 focused on comparing static and interactive heatmaps.

The design explored whether interaction could help users investigate customer activity more efficiently. Filtering provided a way to focus on specific time periods, while the static visualization preserved the broader context.

These approaches informed the final design direction of combining interactive filtering with complementary visualizations.

### Assignment 4: Integrated Visual Analytics

The final assignment extends the previous work by integrating multiple visualizations into one dashboard.

Instead of examining individual charts separately, users can now explore customer activity, working counts, seating availability, and visitor thresholds within the same interface.

The final investigation also revealed limitations in the dataset, including unequal temporal coverage and inconsistent working counts.

### Previous Project Repositories

- [Assignment 1](https://github.com/folakesade/cs424-assignment-1)
- [Assignment 2](https://github.com/folakesade/424_assignment2)
- [Assignment 3](https://github.com/folakesade/424-Assignment-3)

## Task 4: Development Process and Individual Contributions

### Technical Challenge 1: Coordinating Multiple Visualizations

One technical challenge involved ensuring that multiple visualizations responded consistently to the same user inputs.

Rather than maintaining separate filtering logic for every visualization, the final implementation uses a Dash callback that creates a shared filtered dataset.

The callback receives the selected coffee shops, time periods, activity metric, and threshold value. It then generates the corresponding visualizations and summary statistics.

```python
filtered = df[
    df["Coffee Shop"].isin(selected_shops or []) &
    df["Period"].isin(selected_periods or [])
].copy()
```

This approach reduces duplicated filtering logic and helps maintain consistency across the dashboard.

### Technical Challenge 2: Handling Missing Time Periods and Inconsistent Data

Another challenge involved handling differences in temporal coverage between coffee shops.

Not every coffee shop had observations during every time period. Treating missing observations as zero would incorrectly suggest that no customers were present.

The heatmap uses a pivot table and reindexing to preserve the selected categories without replacing missing observations with zero.

```python
heat_data = filtered.pivot_table(
    index="Coffee Shop",
    columns="Period",
    values=metric,
    aggfunc="mean",
    observed=True
).reindex(
    index=selected_shops or [],
    columns=selected_periods or []
)
```

The dashboard also identifies observations where the number of people working exceeds the total number of people counted.

These decisions make the limitations of the dataset more transparent and reduce the possibility of misleading interpretations.

### Testing and Development

The application was run locally using Python and Dash. The dashboard successfully displayed the dataset, summary cards, heatmap, grouped bar chart, scatter plot, and adjustable threshold visualization.

The numerical analysis was also executed separately to verify the reported findings.

### Individual Contributions

**Folake Oluewu**

- Coffee shop observation and data collection.
- Running and testing the final dashboard.
- Generating numerical analysis from the dataset.
- Capturing evidence of the working interface.
- Reviewing and preparing the final project documentation.

## Extra Credit: Interactive Crowding Analysis

The final dashboard includes an adjustable visitor-count threshold that allows users to explore how frequently each coffee shop reaches different activity levels.

The slider changes the threshold and recalculates the percentage of observations that meet or exceed the selected visitor count.

### Analytical Example

| Coffee Shop | At Least 10 Visitors | At Least 13 Visitors | At Least 15 Visitors |
|---|---:|---:|---:|
| Afro Joe's Coffee & Tea | 61.11% | 38.89% | 22.22% |
| Cafe 53 | 16.67% | 5.56% | 0.00% |
| Philz Coffee | 61.11% | 33.33% | 33.33% |

At a threshold of 10 visitors, Afro Joe's and Philz had identical percentages.

However, at a threshold of 15 visitors, Philz had a higher percentage than Afro Joe's. This demonstrates that the comparison between locations changes depending on how high customer activity is defined.

Cafe 53 consistently had the lowest percentage across all three thresholds.

### Limitations

The selected threshold is an exploratory analytical parameter rather than an official measure of overcrowding.

Because coffee shops may have different seating capacities, the same visitor count may represent different crowding conditions at different locations.

The percentages describe the collected observations and should not be interpreted as the probability of encountering these conditions at any randomly selected time.

## Installation and Running Instructions

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the application:

```bash
python3 app.py
```

Open the following address in a web browser:

http://127.0.0.1:8050/

## Project Files

- `app.py` — Interactive dashboard implementation.
- `coffee_shops_clean.csv` — Coffee shop observation dataset.
- `requirements.txt` — Python dependencies.
- `README.md` — Project documentation and analytical findings.
- `screenshots/` — Visual evidence of the final dashboard.

## Conclusion

This project allowed me to explore coffee shop activity through data collection, visualization design, interaction, and analytical reasoning.

The final dashboard demonstrates how multiple coordinated visualizations can provide a more complete understanding of a dataset than individual static charts.

The findings show differences in customer activity, working behavior, and seating availability across the three coffee shops. The project also demonstrates the importance of acknowledging data limitations when developing visualizations and interpreting results.
