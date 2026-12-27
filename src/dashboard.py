
import streamlit as st

st.set_page_config(
    page_title="Staj Takip Platformu",
    page_icon="🎓",
    layout="wide"
)

# Sayfa tasarımı
st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .dashboard-title {
        font-size: 30px;
        font-weight: 700;
        color: #1e293b;
    }

    .dashboard-subtitle {
        color: #64748b;
        font-size: 15px;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

# Sol menü
with st.sidebar:
    st.title("🎓 Staj Takip")
    st.caption("Yönetim Paneli")
    st.divider()

    st.subheader("Menü")
    st.write("📊 Dashboard")
    st.write("📁 Staj Başvuruları")
    st.write("👨‍🎓 Staj Takibi")
    st.write("📈 Raporlama")

    st.divider()
    st.caption("Staj Takip Platformu")

# Ana başlık
st.markdown(
    '<div class="dashboard-title">Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Staj başvuru ve takip süreçlerinin genel görünümü'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Özet istatistik kartları
st.subheader("Genel İstatistikler")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Toplam Başvuru", "—")
col2.metric("Onaylanan Başvuru", "—")
col3.metric("Reddedilen Başvuru", "—")
col4.metric("Aktif Stajyer", "—")

st.caption(
    "İstatistik verileri bir sonraki geliştirme adımında "
    "mevcut proje verileriyle ilişkilendirilecektir."
)

st.divider()

# Filtre alanı
st.subheader("Başvuru ve Staj Görünümü")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    application_status = st.selectbox(
        "Başvuru Durumu",
        ["Tümü", "Taslak", "Beklemede", "Onaylandı", "Reddedildi"]
    )

with filter_col2:
    internship_status = st.selectbox(
        "Staj Durumu",
        ["Tümü", "Aktif", "Tamamlandı"]
    )

st.info(
    "Seçilen filtrelere göre istatistiklerin güncellenmesi "
    "istatistik sorguları geliştirmesi kapsamında yapılacaktır."
)

st.divider()

# Grafik alanları
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Başvuru İstatistikleri")
    st.info("Başvuru grafiği veri bağlantısı sonrasında gösterilecektir.")

with chart_col2:
    st.subheader("Staj Durumu İstatistikleri")
    st.info("Staj grafiği veri bağlantısı sonrasında gösterilecektir.")

st.divider()

st.caption("Staj Takip Platformu | Dashboard")
