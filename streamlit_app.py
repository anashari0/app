import streamlit as st

"""st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
"""


import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Dashboard Data Sederhana")

# 1. Membuat data dummy
data = pd.DataFrame({
    'Bulan': ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
    'Penjualan': np.random.randint(100, 500, 5)
})

st.write("Berikut adalah data contoh:")
st.dataframe(data)

# 2. Visualisasi dengan Matplotlib
st.subheader("Grafik Penjualan")
fig, ax = plt.subplots()
ax.plot(data['Bulan'], data['Penjualan'], marker='o', linestyle='-')
ax.set_title("Tren Penjualan Bulanan")
st.pyplot(fig)

# 3. Interaksi sederhana
if st.button('Klik untuk statistik'):
    st.write(f"Penjualan rata-rata: {data['Penjualan'].mean()}")