
# Future Interns - Data Science & Analytics
## Task 3: Marketing Funnel & Conversion Performance Analysis

### 1. Project Objective
Analyze marketing campaign data to understand funnel conversion rates, channel group performance, monthly trends, and marketing efficiency.

### 2. Dataset Overview
- Total Records: 55,555
- Total Columns: 16
- Missing Values: 0
- Duplicate Records: 0

### 3. Marketing Funnel Analysis

| Funnel Stage | Conversion Rate |
|---|---:|
| Impressions to Clicks | 8.51% |
| Clicks to Leads | 40.04% |
| Leads to Customers | 55.02% |

Overall Conversion Rate: 1.87%

**Key Finding:** The largest relative drop-off occurs between impressions and clicks. Improving ad creatives, audience targeting, and messaging could be investigated as potential ways to improve click-through performance.

### 4. Channel Group Performance

- Highest observed lead-to-customer conversion rate among the top 10 channel groups: Email, Google, YouTube (59.33%).
- Channel combinations are analyzed as recorded channel groups.
- These results show historical performance associations, not proof that a particular channel caused the outcome.

### 5. Monthly Performance

Monthly leads, conversions, and revenue were grouped by campaign date.

Refer to:
- outputs/monthly_conversions_trend.png
- outputs/monthly_performance.csv

### 6. Channel Efficiency

Calculated:
- Cost per Lead
- Cost per Conversion
- Conversion Rate
- Return on Investment (ROI)

Refer to:
- outputs/channel_efficiency.csv

### 7. Recommendations

1. Investigate the low impression-to-click conversion rate.
2. Test different ad creatives and marketing messages.
3. Compare channel groups using conversion rate, acquisition cost, and ROI together.
4. Monitor monthly conversion and revenue trends.
5. Run controlled experiments before making major marketing budget changes.

### 8. Tools Used
- Python
- Pandas
- Matplotlib
- VS Code
- CSV Dataset

### 9. Conclusion

This project analyzed 55,555 marketing campaign records and identified funnel conversion performance, channel group differences, monthly trends, and acquisition efficiency.

The analysis provides useful insights for evaluating marketing performance and identifying areas for further optimization.
