import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
taxi_data = pd.read_csv('/Users/arshkhan/Desktop/PythonProjects/exercises/2017_Yellow_Taxi_Trip_Data.csv')
df = taxi_data[taxi_data['payment_type'].isin([1,2])]
df = df[df['total_amount']>0]
group_by = df.groupby('payment_type')['total_amount']
credit_df = df[df['payment_type']==1]
cash_df = df[df['payment_type']==2]
q1_credit = credit_df['total_amount'].quantile(0.25)
q3_credit = credit_df['total_amount'].quantile(0.75)
iqr_credit = q3_credit - q1_credit
lower_credit = q1_credit - 1.5 * iqr_credit
upper_credit = q3_credit + 1.5 * iqr_credit
credit_df_clean = credit_df[(credit_df['total_amount']>=lower_credit) & (credit_df['total_amount']<=upper_credit)]
q1_cash = cash_df['total_amount'].quantile(0.25)
q3_cash = cash_df['total_amount'].quantile(0.75)
iqr_cash = q3_cash - q1_cash
lower_cash = q1_cash - 1.5 * iqr_cash
upper_cash = q3_cash + 1.5 * iqr_cash
cash_df_clean = cash_df[(cash_df['total_amount']>=lower_cash) & (cash_df['total_amount']<=upper_cash)]
df_clean = pd.concat([credit_df_clean, cash_df_clean])
desc_stats_clean = df_clean.groupby('payment_type')['total_amount'].describe()
# print(desc_stats_clean)
# sns.boxplot(x='payment_type', y='total_amount', data=df_clean)
# plt.xticks([0,1], ['Credit Card', 'Cash'])
# plt.title("Fare Amount by Payment Type (Outliers Removed)")
# plt.show()
#hypothesis testing: two sample t test-
sampled_credit = credit_df_clean.sample(n=1000, replace=True, random_state=89927)
sampled_cash = cash_df_clean.sample(n=1000, replace=True, random_state=27965)
mean_credit = sampled_credit['total_amount'].mean()
mean_cash = sampled_cash['total_amount'].mean()
mean_difference = mean_credit - mean_cash
print('Mean Fare Amount for credit payments: ', mean_credit)
print('Mean Fare Amount cash payments: ', mean_cash)
print('Mean Difference: ' + str(mean_difference))
t_test = stats.ttest_ind(a=sampled_credit['total_amount'], b=sampled_cash['total_amount'], equal_var=False)
print(t_test)
significance_level = 0.05
p_value = t_test.pvalue
if p_value < significance_level:
    print('There is a statistically significant difference in fares as the significance level of 5% is greater than the p-value of', p_value)
else:
    print('There is no statistically significant difference in fares as the significance level of 5% is smaller than the p-value of', p_value)
