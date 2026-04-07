import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# =================================================================
# KONFIGURASI HALAMAN
# =================================================================
st.set_page_config(
    page_title='Credit Risk Dashboard',
    layout='wide'
)

# =================================================================
# LOAD & CLEAN DATA
# =================================================================
@st.cache_data
def load_data():
    df = pd.read_csv('credit_risk_dataset.csv')
    df.columns = df.columns.str.strip()
    # Hapus outlier logika
    df = df[df['person_age'] <= 100]
    df = df[df['person_emp_length'] <= 60]
    # Imputasi missing values
    df['loan_int_rate'] = df['loan_int_rate'].fillna(df['loan_int_rate'].median())
    df['person_emp_length'] = df['person_emp_length'].fillna(df['person_emp_length'].median())
    # Hapus duplikat
    df = df.drop_duplicates()
    # Mapping label
    df['loan_status_label'] = df['loan_status'].map({0: 'Non-Default', 1: 'Default'})
    return df

df = load_data()

# =================================================================
# HEADER DASHBOARD
# =================================================================
st.title('Credit Risk Analysis Dashboard')
st.markdown('Analisis risiko kredit berdasarkan profil peminjam dan karakteristik pinjaman')
st.markdown('---')

# =================================================================
# METRIC CARDS
# =================================================================
total = len(df)
total_default = df['loan_status'].sum()
default_rate = df['loan_status'].mean()
avg_income = df['person_income'].mean()
avg_loan = df['loan_amnt'].mean()
avg_int_rate = df['loan_int_rate'].mean()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric('Total Peminjam', f'{total:,}')
col2.metric('Total Default', f'{total_default:,}')
col3.metric('Default Rate', f'{default_rate:.1%}')
col4.metric('Rata-rata Pendapatan', f'${avg_income:,.0f}')
col5.metric('Rata-rata Pinjaman', f'${avg_loan:,.0f}')

st.markdown('---')

# =================================================================
# PERTANYAAN 1: FAKTOR YANG MEMPENGARUHI DEFAULT
# =================================================================
st.subheader('Pertanyaan 1: Faktor yang Mempengaruhi Default')

col_a, col_b = st.columns(2)

# Chart 1a: Default Rate per Loan Grade
with col_a:
    st.markdown('**Default Rate per Loan Grade**')
    grade_default = df.groupby('loan_grade')['loan_status'].mean().reset_index()
    grade_default.columns = ['loan_grade', 'default_rate']

    bar_colors = ['#4CAF50' if x < 0.3 else '#FF9800' if x < 0.6 else '#F44336'
                  for x in grade_default['default_rate']]

    fig1, ax1 = plt.subplots(figsize=(8, 4))
    bars = ax1.bar(grade_default['loan_grade'], grade_default['default_rate'], color=bar_colors)
    ax1.set_xlabel('Loan Grade')
    ax1.set_ylabel('Default Rate')
    ax1.set_title('Default Rate per Loan Grade', fontweight='bold')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x:.0%}'))
    for bar, val in zip(bars, grade_default['default_rate']):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                 f'{val:.1%}', ha='center', fontsize=9, fontweight='bold')
    plt.tight_layout()
    st.pyplot(fig1)
    plt.close(fig1)

# Chart 1b: Default Rate per Loan Intent
with col_b:
    st.markdown('**Default Rate per Tujuan Pinjaman**')
    intent_default = df.groupby('loan_intent')['loan_status'].mean().sort_values(ascending=False).reset_index()
    intent_default.columns = ['loan_intent', 'default_rate']

    fig2, ax2 = plt.subplots(figsize=(8, 4))
    sns.barplot(data=intent_default, x='loan_intent', y='default_rate',
                palette='RdYlGn_r', ax=ax2)
    ax2.set_title('Default Rate per Tujuan Pinjaman', fontweight='bold')
    ax2.set_xlabel('Tujuan Pinjaman')
    ax2.set_ylabel('Default Rate')
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x:.0%}'))
    plt.xticks(rotation=30, ha='right')
    plt.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

st.markdown('---')

# =================================================================
# PERTANYAAN 2: PROFIL DEMOGRAFIS PEMINJAM BERISIKO
# =================================================================
st.subheader('Pertanyaan 2: Profil Demografis Peminjam Berisiko')

col_c, col_d = st.columns(2)

# Chart 2a: Default Rate per Home Ownership
with col_c:
    st.markdown('**Default Rate per Kepemilikan Rumah**')
    ownership_default = df.groupby('person_home_ownership')['loan_status'].mean().sort_values(ascending=False).reset_index()
    ownership_default.columns = ['ownership', 'default_rate']

    fig3, ax3 = plt.subplots(figsize=(8, 4))
    colors3 = ['#F44336', '#FF9800', '#2196F3', '#4CAF50']
    bars3 = ax3.bar(ownership_default['ownership'], ownership_default['default_rate'], color=colors3)
    ax3.set_title('Default Rate per Kepemilikan Rumah', fontweight='bold')
    ax3.set_xlabel('Kepemilikan Rumah')
    ax3.set_ylabel('Default Rate')
    ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{x:.0%}'))
    for bar, val in zip(bars3, ownership_default['default_rate']):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
                 f'{val:.1%}', ha='center', fontsize=10, fontweight='bold')
    plt.tight_layout()
    st.pyplot(fig3)
    plt.close(fig3)

# Chart 2b: Distribusi Usia per Status
with col_d:
    st.markdown('**Distribusi Usia: Default vs Non-Default**')
    fig4, ax4 = plt.subplots(figsize=(8, 4))
    for label, color in [('Non-Default', '#2196F3'), ('Default', '#F44336')]:
        subset = df[df['loan_status_label'] == label]
        ax4.hist(subset['person_age'], bins=30, alpha=0.6, label=label, color=color)
    ax4.set_title('Distribusi Usia per Status Pinjaman', fontweight='bold')
    ax4.set_xlabel('Usia (tahun)')
    ax4.set_ylabel('Frekuensi')
    ax4.legend()
    plt.tight_layout()
    st.pyplot(fig4)
    plt.close(fig4)

# Chart 2c: Distribusi Pendapatan
st.markdown('**Distribusi Pendapatan: Default vs Non-Default**')
fig5, ax5 = plt.subplots(figsize=(12, 4))
for label, color in [('Non-Default', '#2196F3'), ('Default', '#F44336')]:
    subset = df[df['loan_status_label'] == label]
    ax5.hist(subset['person_income'], bins=50, alpha=0.6, label=label, color=color)
ax5.set_title('Distribusi Pendapatan per Status Pinjaman', fontweight='bold')
ax5.set_xlabel('Pendapatan (USD)')
ax5.set_ylabel('Frekuensi')
ax5.legend()
plt.tight_layout()
st.pyplot(fig5)
plt.close(fig5)

st.markdown('---')

# =================================================================
# PERTANYAAN 3: DISTRIBUSI SUKU BUNGA PER LOAN GRADE
# =================================================================
st.subheader('Pertanyaan 3: Distribusi Suku Bunga per Loan Grade')

col_e, col_f = st.columns(2)

# Chart 3a: Box Plot Suku Bunga per Grade
with col_e:
    st.markdown('**Box Plot Suku Bunga per Loan Grade**')
    fig6, ax6 = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x='loan_grade', y='loan_int_rate',
                order=['A','B','C','D','E','F','G'],
                palette='RdYlGn_r', ax=ax6)
    ax6.set_title('Distribusi Suku Bunga per Loan Grade', fontweight='bold')
    ax6.set_xlabel('Loan Grade')
    ax6.set_ylabel('Suku Bunga (%)')
    plt.tight_layout()
    st.pyplot(fig6)
    plt.close(fig6)

# Chart 3b: Korelasi Heatmap
with col_f:
    st.markdown('**Korelasi Antar Variabel Numerik**')
    fig7, ax7 = plt.subplots(figsize=(8, 4))
    corr_matrix = df.corr(numeric_only=True)
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='RdBu_r',
                center=0, ax=ax7, annot_kws={'size': 8})
    ax7.set_title('Korelasi Antar Variabel', fontweight='bold')
    plt.tight_layout()
    st.pyplot(fig7)
    plt.close(fig7)

st.markdown('---')

# =================================================================
# CONCLUSION
# =================================================================
st.subheader('Conclusion')

col_g, col_h, col_i = st.columns(3)

with col_g:
    st.info("""
    **Pertanyaan 1: Faktor Default**

    Loan Grade adalah faktor paling signifikan.
    Grade G memiliki default rate **98.4%**,
    sementara Grade A hanya **10%**.
    Debt Consolidation memiliki default rate
    tertinggi di antara tujuan pinjaman (28.6%).
    """)

with col_h:
    st.warning("""
    **Pertanyaan 2: Profil Demografis**

    Peminjam dengan status **RENT** dan **OTHER**
    memiliki default rate >30%. Peminjam yang
    sudah memiliki rumah (**OWN**) hanya 7.5%.
    Pendapatan rendah dan proporsi pinjaman
    tinggi menjadi indikator utama risiko default.
    """)

with col_i:
    st.success("""
    **Pertanyaan 3: Suku Bunga**

    Terdapat hubungan linear antara loan grade
    dan suku bunga. Grade A rata-rata ~8%,
    sementara Grade G bisa mencapai >20%.
    Konsisten dengan prinsip **risk-based pricing**
    di industri perbankan.
    """)

st.markdown('---')
st.caption('Copyright © 2026 - Credit Risk Analysis Dashboard')
