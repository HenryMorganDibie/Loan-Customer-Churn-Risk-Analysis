# Business Presentation Outline: A Plan to Reduce Customer Churn

## 1. Executive Summary
**The Problem:** The company is experiencing a significant rate of customer churn, particularly among one-time borrowers who take a single loan and do not return.

**The Solution:** I have developed a predictive model that identifies and prioritizes the customers most likely to churn.

**The Recommendation:** I propose a targeted pilot program to proactively engage these high-risk customers with a personalized offer, with the goal of increasing retention and customer lifetime value.

---

## 2. The Problem: What is Customer Churn?
Based on our data, a customer is considered **"churned"** if they have only taken a single loan from us that is now *Fully Recovered*. Our analysis shows that this group of customers makes up a significant portion of our overall churn rate.

---

## 3. Key Findings from Data Analysis
Our model revealed that churn is driven by a combination of customer behavior and product characteristics.

The customers leaving are not our high-value, repeat clients. Instead, they are typically one-time borrowers with the following characteristics:

- **Overall Churn Risk:** The average churn risk across all customers is low, at **0.06**.
- **Lower Loan Value:** They consistently take out smaller loans with lower total interest charged compared to retained customers.
- **Geographic Hotspots:** Churn is exceptionally high in specific states such as **Rivers**, **Osun**, and **Niger**, indicating a localized problem.
- **Brand-Specific Churn:** Certain brands, such as **MSS** (0.89) and **Dubic** (0.67), are associated with a very high churn rate.

---

## 4. The Proposed Solution: A Targeted Pilot Program
To combat this churn, I will launch a controlled experiment using our predictive model's output.

**Pilot Group:** I have identified the **top 100 customers most likely to churn**.

**A/B Test Setup:**
- **Treatment Group (50 customers):** Will receive a personalized SMS/email offer for a small incentive (e.g., a **1% interest rate discount**) on their next loan, triggered a few days after their first loan is repaid.
- **Control Group (50 customers):** Will receive no special offer.

---

## 5. How We Will Measure Success
We will prove the effectiveness of this program by measuring its direct impact on customer retention.

- **Key Metric:** Track the percentage of customers in each group who take a **second loan within 30–60 days**.
- **Project ROI:** The difference in retention rate between the Treatment Group and the Control Group will be the direct, quantifiable value of this project.

---

## 6. Next Steps
1. **Export the Customer List:** Use the generated `at_risk_customers.csv` file to provide the marketing team with the exact phone numbers for the Treatment and Control groups.
2. **Launch the Campaign:** Implement the automated communication system to deliver the offer to the Treatment Group.
3. **Monitor & Report:** After the pilot period, analyze the results and present the final ROI to the business.
```eof