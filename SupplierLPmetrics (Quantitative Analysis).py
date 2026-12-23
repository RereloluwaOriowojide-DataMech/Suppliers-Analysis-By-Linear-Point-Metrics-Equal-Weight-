import pandas as pd
import numpy as np

Raw_bid = pd.read_csv('C:/Users/akola/OneDrive/Documents/Suppliers Bid/supplier_selection_80_bidders.csv')
#Extracting Bid Numericals
N_bid = Raw_bid[['Supplier_ID','Region','Unit_Cost_NGN','Freight_Per_Unit_NGN','Landed_Cost_NGN','Cpk_Burst_Strength','Defect_Rate_PPM','Lead_Time_Days','On_Time_Delivery_Pct','Net_Profit_Margin_Pct','Payment_Terms_Days','MOQ_Units','Moisture_Reject_Pct','Max_Monthly_Capacity','Capacity_Buffer_Pct','Reliability_Audit_1to5','Seasonal_Disruption_Risk_1to5' ]]

#Normalizing Unit Cost (Minimization)
Cost_Range = np.max(N_bid['Unit_Cost_NGN']) - np.min(N_bid['Unit_Cost_NGN'])
N_bid['Normalized_Cost'] = np.square((((np.max(N_bid['Unit_Cost_NGN']) - N_bid['Unit_Cost_NGN']))/Cost_Range)-1)
#Normalizing Freights Per Unit NGN (Minimization)
Freight_Range = np.max(N_bid['Freight_Per_Unit_NGN']) - np.min(N_bid['Freight_Per_Unit_NGN'])
N_bid['Normalized_Freight_Cost'] = np.square((((np.max(N_bid['Freight_Per_Unit_NGN']) - N_bid['Freight_Per_Unit_NGN']))/Freight_Range)-1)
#Normalizing Landed Cost (Minimization)
Landed_Range = np.max(N_bid['Landed_Cost_NGN']) - np.min(N_bid['Landed_Cost_NGN'])
N_bid['Normalized_Landed_Cost'] = np.square((((np.max(N_bid['Landed_Cost_NGN']) - N_bid['Landed_Cost_NGN']))/Landed_Range)-1)
#Normalizing Cpk Burst Strength (Maximization)
Cpk_Range = np.max(N_bid['Cpk_Burst_Strength']) - np.min(N_bid['Cpk_Burst_Strength'])
N_bid['Normalized_Cpk_Burst_Strength'] = np.square(((N_bid['Cpk_Burst_Strength'] - np.min(N_bid['Cpk_Burst_Strength']))/Cpk_Range)-1)
#Normalizing Defects PPM (Minimization)
Defect_PPM_Range = np.max(N_bid['Defect_Rate_PPM']) - np.min(N_bid['Defect_Rate_PPM'])
N_bid['Normalized_Defect_Rate_PPM'] = np.square((((np.max(N_bid['Defect_Rate_PPM']) - N_bid['Defect_Rate_PPM']))/Defect_PPM_Range)-1)
#Normalizing Lead Time Days (Minimization)
Lead_Time_Range = np.max(N_bid['Lead_Time_Days']) - np.min(N_bid['Lead_Time_Days'])
N_bid['Normalized_Lead_Time_Days'] = np.square(((np.max(N_bid['Lead_Time_Days']) - N_bid['Lead_Time_Days'])/Lead_Time_Range)-1)
#Normalizing On Time Delivery Pct (Maximization)
Delivery_Time_Range = np.max(N_bid['On_Time_Delivery_Pct']) - np.min(N_bid['On_Time_Delivery_Pct'])
N_bid['Normalized_On_Time_Delivery_Pct'] = np.square(((N_bid['On_Time_Delivery_Pct'] - np.min(N_bid['On_Time_Delivery_Pct']))/Delivery_Time_Range)-1)
#Normalizing Net Profit Margin Pct (Maximization) #THE TARGET
Net_Profit_Range = np.max(N_bid['Net_Profit_Margin_Pct']) - np.min(N_bid['Net_Profit_Margin_Pct'])
N_bid['Normalized_Net_Profit_Margin_Pct'] = np.square(((N_bid['Net_Profit_Margin_Pct'] - np.min(N_bid['Net_Profit_Margin_Pct']))/Net_Profit_Range)-1)
#Normalizing Payment Terms Days (Maximization)
Payment_Time_Range = np.max(N_bid['Payment_Terms_Days']) - np.min(N_bid['Payment_Terms_Days'])
N_bid['Normalized_Payment_Terms_Days'] = np.square(((N_bid['Payment_Terms_Days'] - np.min(N_bid['Payment_Terms_Days']))/Payment_Time_Range)-1)
#Normalizing MOQ Units (Minimization)
MOQ_Units_Range = np.max(N_bid['MOQ_Units']) - np.min(N_bid['MOQ_Units'])
N_bid['Normalized_MOQ_Units'] = np.square((((np.max(N_bid['MOQ_Units']) - N_bid['MOQ_Units']))/MOQ_Units_Range)-1)
#Normalizing Moisture Reject Pct
Moisture_Reject_Range = np.max(N_bid['Moisture_Reject_Pct']) - np.min(N_bid['Moisture_Reject_Pct'])
N_bid['Normalized_Moisture_Reject_Pct'] = np.square((((np.max(N_bid['Moisture_Reject_Pct']) - N_bid['Moisture_Reject_Pct']))/Moisture_Reject_Range)-1)
#Normalizing Max Monthly Capacity (Maximization)
Monthly_Capacity_Range = np.max(N_bid['Max_Monthly_Capacity']) - np.min(N_bid['Max_Monthly_Capacity'])
N_bid['Normalized_Max_Monthly_Capacity'] = np.square((((N_bid['Max_Monthly_Capacity']) - np.min(N_bid['Max_Monthly_Capacity']))/Monthly_Capacity_Range)-1)
#Normalizing Capacity Buffer Pct(Maximization)
Capacity_Buffer_Range = np.max(N_bid['Capacity_Buffer_Pct']) - np.min(N_bid['Capacity_Buffer_Pct'])
N_bid['Normalized_Capacity_Buffer_Pct'] = np.square(((N_bid['Capacity_Buffer_Pct'] - np.min(N_bid['Capacity_Buffer_Pct']))/Capacity_Buffer_Range)-1)
#Normalizing Reliability Audit Pct (Maximization)
Reliability_Audit_Range = np.max(N_bid['Reliability_Audit_1to5']) - np.min(N_bid['Reliability_Audit_1to5'])
N_bid['Normalized_Reliabilty_Audit_1to5'] = np.square(((N_bid['Reliability_Audit_1to5'] - np.min(N_bid['Reliability_Audit_1to5']))/Reliability_Audit_Range)-1)
#Normalizing Seasonal Disruption Risk 1to5 (Minimization)
Disruption_Risk_Range = np.max(N_bid['Seasonal_Disruption_Risk_1to5']) - np.min(N_bid['Seasonal_Disruption_Risk_1to5'])
N_bid['Normalized_Disruption_Risk'] = np.square((((np.max(N_bid['Seasonal_Disruption_Risk_1to5'])) - N_bid['Seasonal_Disruption_Risk_1to5'])/Disruption_Risk_Range)-1)

#Summing up Points
N_bid['Linear_Points'] = N_bid['Normalized_Capacity_Buffer_Pct'] + N_bid['Normalized_Cost'] + N_bid['Normalized_Cpk_Burst_Strength'] + N_bid['Normalized_Defect_Rate_PPM'] + N_bid['Normalized_Disruption_Risk'] + N_bid['Normalized_Freight_Cost'] + N_bid['Normalized_Landed_Cost'] + N_bid['Normalized_Max_Monthly_Capacity'] + N_bid['Normalized_Moisture_Reject_Pct'] + N_bid['Normalized_MOQ_Units'] + N_bid['Normalized_Net_Profit_Margin_Pct'] +N_bid['Normalized_On_Time_Delivery_Pct'] + N_bid['Normalized_Reliabilty_Audit_1to5'] + N_bid['Normalized_Payment_Terms_Days'] + N_bid['Normalized_Lead_Time_Days']

#SELECTION TABLE BASED ON NUMERICALS
S_Table = N_bid[['Supplier_ID', 'Region','Linear_Points']].sort_values(by=["Region","Linear_Points"], ascending=True).query("Region == 'South'")
print(S_Table.head(80))