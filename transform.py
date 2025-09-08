#Tracking historical changes to customer attributes in a MySQL database for audit purposes.
#SDC Type-II ,mapping

import pandas as pd

def transform_data(df):
    priority = {'Credit Card' : 'Very High',
                'Debit Card' : 'High',
                'PayPal' : 'Medium',
                'Cash' : 'Low'
                }
    df['priority'] = df['payment_method'].map(priority)
   
    def categorize(amount):
        if amount > 2500 :
            return 'High'
        elif amount > 1500 :
            return 'Medium'
        else:
            return 'Low'
    df['spendings'] = df['amount'].apply(categorize)
    return df

