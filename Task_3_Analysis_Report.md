# Future Interns – Data Science & Analytics

## Task 3: Marketing Funnel & Conversion Performance Analysis

### 1. Project Objective

The objective of this project is to analyze marketing campaign data to understand funnel conversion rates, identify conversion drop-offs, compare channel group performance, evaluate monthly trends, and measure marketing efficiency.

The analysis aims to identify opportunities to improve marketing performance through data-driven insights and recommendations.

### 2. Dataset Overview

The dataset contains marketing campaign information collected across different marketing channels and time periods.

**Dataset Details:**

- Total Records: 55,555
- Total Columns: 16
- Missing Values: 0
- Duplicate Records: 0
- Analysis Period: January 2024 – December 2025

**Tools and Technologies:**
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

### 3. Marketing Funnel Analysis

The marketing funnel was analyzed using four stages:

1. Impressions
2. Clicks
3. Leads
4. Conversions

**Funnel Metrics:**

| Funnel Stage | Total Count | Conversion Rate |
|---|---:|---:|
| Impressions | 3,060,407,471 | - |
| Clicks | 260,445,757 | 8.51% |
| Leads | 104,291,797 | 40.04% |
| Conversions | 57,380,922 | 55.02% |

**Overall Conversion Rate:** 1.87%

**Key Findings:**

- The impression-to-click conversion rate is 8.51%.
- The click-to-lead conversion rate is 40.04%.
- The lead-to-customer conversion rate is 55.02%.
- The largest relative drop-off occurs between impressions and clicks.

**Business Insights:**

The impression-to-click stage represents the biggest opportunity for further investigation. Improving advertisement creatives, audience targeting, and marketing messages may help attract more clicks.

Refer to: `outputs/funnel_conversion.png`

### 4. Channel Group Performance Analysis

Marketing performance was analyzed by grouping campaigns according to the recorded `Channel_Used` combinations.

**Key Findings:**

The following channel groups achieved the highest lead-to-customer conversion rates among the top 10 groups:

| Channel Group | Conversion Rate |
|---|---:|
| Email, Google, YouTube | 59.33% |
| Facebook, Instagram, Google | 58.70% |
| Instagram, Facebook, Email | 58.36% |
| YouTube, Google, Email | 58.20% |
| YouTube, WhatsApp, Facebook | 58.03% |

**Business Insights:**

- Email, Google, YouTube recorded the highest conversion rate among the top 10 channel groups.
- Different channel groups showed different conversion performance.
- Comparing channel groups can help identify combinations worth investigating further.

**Recommendation:**

Study the performance of higher-converting channel groups and validate their results through controlled marketing experiments.

Note: Channel combinations are analyzed as recorded groups. These results show historical associations and do not prove that an individual channel caused the conversions.

Refer to: `outputs/channel_performance.csv` and `outputs/top_channel_groups.png`

### 5. Monthly Performance Analysis

Monthly leads, conversions, and revenue were analyzed across 24 months (January 2024 to December 2025).

**Key Findings:**

- August 2024 recorded the highest monthly leads (7,649,599).
- August 2024 also recorded the highest conversions (4,193,143) and revenue (2,100,988,581).
- July 2025 recorded the lowest leads (1,613,449).
- August 2025 recorded the lowest conversions (882,394) and revenue (441,162,857).
- Overall lead-to-customer conversion rate was approximately 55.02%.

**Business Insights:**

1. Marketing lead volume changed significantly during the analyzed period.
2. Conversion volume generally followed changes in lead volume.
3. The overall conversion rate remained relatively stable, suggesting that lower lead volume should be investigated alongside conversion efficiency.
4. The substantial changes in monthly volume should be investigated by checking campaign activity, reporting coverage, and campaign mix.

**Recommendation:**

Monitor monthly lead generation, conversion rates, and revenue together. Investigate periods with major volume changes before making marketing budget decisions.

Refer to:
- `outputs/monthly_conversions_trend.png`
- `outputs/monthly_performance.csv`

### 6. Channel Efficiency Analysis

Channel efficiency was evaluated using the following metrics:

- Cost per Lead (CPL)
- Cost per Conversion
- Conversion Rate
- Return on Investment (ROI)

**Key Findings:**

- Highest calculated ROI: Google, WhatsApp, YouTube (226,104.39%).
- Lowest Cost per Lead: Google, WhatsApp, YouTube (0.13).
- Lowest Cost per Conversion: Google, WhatsApp, YouTube (0.24).
- Highest lead-to-customer conversion rate: Email, Google, YouTube (59.33%).

**Business Insights:**

1. Google, WhatsApp, YouTube demonstrated the strongest calculated acquisition efficiency among the channel groups.
2. Email, Google, YouTube achieved the highest conversion rate.
3. The best-performing group depends on the metric being evaluated.
4. Comparing conversion rates, acquisition costs, and ROI together provides a more balanced view of marketing performance.

**Recommendations:**

1. Investigate the performance of high-ROI channel groups.
2. Study why Email, Google, YouTube achieves a higher conversion rate.
3. Monitor acquisition costs and conversion performance regularly.
4. Validate findings through controlled marketing experiments before reallocating budgets.

**Important Note:** ROI was calculated using the formula:

ROI = ((Revenue - Acquisition Cost) / Acquisition Cost) × 100

The dataset's original cost and revenue units and definitions should be validated before using these ROI values for actual financial decisions.

Refer to:
- `outputs/channel_efficiency.csv`
- `outputs/top_channel_groups.png`

### 7. Business Recommendations

Based on the analysis, the following recommendations can help improve marketing performance:

1. **Improve Click-Through Rate:** Investigate advertisement creatives, audience targeting, and messaging to improve the impression-to-click rate.
2. **Optimize Channel Groups:** Compare channel groups using conversion rate, acquisition cost, and ROI.
3. **Monitor Monthly Trends:** Track leads, conversions, and revenue every month.
4. **Investigate Volume Changes:** Check campaign activity, reporting coverage, and campaign mix during periods with major changes.
5. **Measure Marketing Efficiency:** Monitor Cost per Lead and Cost per Conversion regularly.
6. **Run Experiments:** Test marketing strategies before making major budget allocation decisions.

### 8. Tools and Technologies Used

- **Python:** Data analysis and calculations.
- **Pandas:** Data cleaning, grouping, and analysis.
- **NumPy:** Numerical operations.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical visualization.
- **VS Code:** Development environment.
- **CSV:** Dataset storage and analysis.

### 9. Conclusion

This project analyzed 55,555 marketing campaign records to understand marketing funnel performance, channel group efficiency, and monthly trends.

**Key Findings:**

- Overall conversion rate was 1.87%.
- Lead-to-customer conversion rate was 55.02%.
- Email, Google, YouTube had the highest lead-to-customer conversion rate (59.33%) among the top 10 channel groups.
- August 2024 recorded the highest monthly conversions.
- Google, WhatsApp, YouTube had the highest calculated ROI.

The analysis highlights opportunities to improve click-through performance, monitor channel group efficiency, and investigate monthly changes in campaign volume.

ROI values should be validated against the dataset's original cost and revenue definitions before making financial decisions.

This project helped apply Python, Pandas, and data visualization techniques to a real-world marketing analysis problem.