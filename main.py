import pandas as pd
import numpy as np

detrack_data = pd.DataFrame({
    'Order ID': [' 101 ', '102', '103 '],
    'Date promised': ['01.05.2026', '02.05.2026', '03.05.2026'],
    'Tracking status': ['Failed', 'Failed', 'Success'],
    'Name': ['Driver A', 'Driver B', 'Driver A'],
    'Time': ['10:30', '20:00', '14:00'],
    'Reason': ['Closed', 'No access', None]
})

order_header = pd.DataFrame({
    'oh_cust_order_ref': ['101', '102'],
    'Total margin': [50.5, 30.0],
    'Weight': [10.2, 5.4],
    'Opening Time': ['09:00', '08:00'],
    'Closing Time': ['18:00', '17:00']
})

df = detrack_data.copy()
df['Order ID'] = df['Order ID'].str.strip()
df = df[df['Tracking status'] == 'Failed']

final_df = pd.merge(
    df,
    order_header,
    left_on='Order ID',
    right_on='oh_cust_order_ref',
    how='left'
)



def get_delivery_status(row):
    try:
        dt = pd.to_datetime(row['Time']).time()
        open_t = pd.to_datetime(row['Opening Time']).time()
        close_t = pd.to_datetime(row['Closing Time']).time()

        if dt < open_t: return 'before opening'
        if dt > close_t: return 'after closing'
        return 'in working hours'
    except:
        return 'no shop hours'


final_df['delivery_status'] = final_df.apply(get_delivery_status, axis=1)


print("Результат аналізу невдалих доставок:")
print(final_df[['Order ID', 'Name', 'Reason', 'delivery_status']])