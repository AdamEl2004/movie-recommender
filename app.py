import streamlit as st
import sys, os

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from model.recommender import load_data, build_tags, build_model, recommend, get_movie_details

st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;500;600&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #0A0A0A !important;
    font-family: 'Inter', sans-serif !important;
    color: #FFFFFF !important;
}

#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

.block-container {
    max-width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* NAV */
.nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 1.4rem 3rem;
    position: sticky;
    top: 0;
    z-index: 100;
    background: rgba(10,10,10,0.92);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255,255,255,0.06);
}
.nav-logo {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.8rem;
    letter-spacing: 0.08em;
    color: #FFFFFF;
}
.nav-logo span { color: #E50914; }
.nav-links {
    display: flex;
    gap: 2rem;
    font-size: 0.8rem;
    font-weight: 500;
    color: rgba(255,255,255,0.5);
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* HERO */
.hero {
    padding: 5rem 3rem 4rem;
    max-width: 700px;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(229,9,20,0.12);
    border: 1px solid rgba(229,9,20,0.3);
    border-radius: 100px;
    padding: 0.3rem 0.9rem;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #E50914;
    margin-bottom: 1.5rem;
}
.hero-badge::before {
    content: '';
    width: 6px;
    height: 6px;
    background: #E50914;
    border-radius: 50%;
}
.hero-h1 {
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(3.5rem, 6vw, 6rem);
    line-height: 0.95;
    letter-spacing: 0.02em;
    color: #FFFFFF;
    margin-bottom: 1.2rem;
}
.hero-h1 span { color: #E50914; }
.hero-sub {
    font-size: 0.95rem;
    font-weight: 300;
    color: rgba(255,255,255,0.45);
    line-height: 1.75;
    max-width: 440px;
    margin-bottom: 2.5rem;
}

/* SEARCH BAR */
.search-wrap {
    padding: 0 3rem;
    margin-bottom: 3rem;
}
.search-label {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.3);
    margin-bottom: 0.7rem;
}

[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #FFFFFF !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    box-shadow: none !important;
    transition: all 0.2s !important;
}
[data-testid="stSelectbox"] > div > div:hover {
    border-color: rgba(229,9,20,0.5) !important;
    background: rgba(255,255,255,0.07) !important;
}
[data-testid="stSelectbox"] label {
    font-size: 0.65rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    color: rgba(255,255,255,0.3) !important;
}

[data-testid="stButton"] button {
    background: #E50914 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    padding: 0.7rem 1.6rem !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 20px rgba(229,9,20,0.3) !important;
    width: 100% !important;
    margin-top: 1.55rem !important;
}
[data-testid="stButton"] button:hover {
    background: #FF0A16 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 30px rgba(229,9,20,0.45) !important;
}

/* SECTION */
.section-header {
    padding: 0 3rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: baseline;
    gap: 1rem;
}
.section-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.6rem;
    letter-spacing: 0.05em;
    color: #FFFFFF;
}
.section-sub {
    font-size: 0.75rem;
    color: rgba(255,255,255,0.3);
    font-weight: 400;
}

/* POSTER GRID */
.poster-scroll {
    padding: 0 3rem 3rem;
}

/* MOVIE CARD via st.image */
[data-testid="stImage"] img {
    border-radius: 10px !important;
    transition: all 0.3s ease !important;
    width: 100% !important;
}
[data-testid="stImage"] img:hover {
    transform: scale(1.04) !important;
    box-shadow: 0 20px 50px rgba(0,0,0,0.7) !important;
}

.movie-label {
    font-size: 0.75rem;
    font-weight: 500;
    color: rgba(255,255,255,0.7);
    margin-top: 0.4rem;
    line-height: 1.3;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.movie-rating-small {
    font-size: 0.68rem;
    color: #E50914;
    font-weight: 600;
    margin-top: 0.15rem;
}

/* RESULT BANNER */
.result-banner {
    margin: 0 3rem 2.5rem;
    padding: 1.2rem 1.8rem;
    background: rgba(229,9,20,0.08);
    border: 1px solid rgba(229,9,20,0.2);
    border-radius: 12px;
    font-size: 0.85rem;
    color: rgba(255,255,255,0.6);
}
.result-banner strong { color: #FFFFFF; font-weight: 600; }

/* DIVIDER */
.divider {
    height: 1px;
    background: rgba(255,255,255,0.06);
    margin: 0 3rem 3rem;
}

/* FOOTER */
.footer {
    padding: 2rem 3rem;
    border-top: 1px solid rgba(255,255,255,0.06);
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 3rem;
}
.footer-logo {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.1rem;
    color: rgba(255,255,255,0.2);
    letter-spacing: 0.08em;
}
.footer-r {
    font-size: 0.65rem;
    color: rgba(255,255,255,0.15);
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)


# ── MODEL ───────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def get_model():
    df = load_data()
    df = build_tags(df)
    similarity = build_model(df)
    return df, similarity

@st.cache_data(show_spinner=False)
def fetch_details(title):
    return get_movie_details(title)

with st.spinner(""):
    df, similarity = get_model()

movie_list = sorted(df["title"].tolist())

POPULAR = [
    "The Dark Knight", "Inception", "Interstellar", "The Godfather",
    "Pulp Fiction", "Fight Club", "The Matrix", "Goodfellas",
    "Schindler's List", "Avatar"
]


# ── NAV ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="nav">
  <div class="nav-logo">CINE<span>MATCH</span></div>
  <div class="nav-links">
    <span>Découvrir</span>
    <span>Tendances</span>
    <span>À propos</span>
  </div>
</div>
""", unsafe_allow_html=True)


# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">IA · Algorithme de recommandation</div>
  <h1 class="hero-h1">TROUVEZ<br>VOTRE <span>PROCHAIN</span><br>FILM.</h1>
  <p class="hero-sub">
    Notre moteur analyse genres, thèmes, acteurs et réalisateurs
    pour vous recommander les 5 films les plus proches de celui que vous aimez.
  </p>
</div>
""", unsafe_allow_html=True)


# ── SEARCH ───────────────────────────────────────────────────────────────────
st.markdown('<div class="search-wrap">', unsafe_allow_html=True)
col_sel, col_btn, col_empty = st.columns([3, 1, 2])
with col_sel:
    selected = st.selectbox("Choisissez un film", movie_list, index=movie_list.index("The Dark Knight"))
with col_btn:
    clicked = st.button("Trouver →")
st.markdown('</div>', unsafe_allow_html=True)


# ── POPULAR FILMS ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-header">
  <div class="section-title">FILMS POPULAIRES</div>
  <div class="section-sub">Cliquez ou cherchez dans la barre ci-dessus</div>
</div>
<div class="poster-scroll">
""", unsafe_allow_html=True)

pop_cols = st.columns(10)
for i, title in enumerate(POPULAR):
    details = fetch_details(title)
    with pop_cols[i]:
        if details["poster"]:
            st.image(details["poster"], use_container_width=True)
        st.markdown(f"""
        <div class="movie-label">{title}</div>
        <div class="movie-rating-small">★ {details['rating']}</div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ── RECOMMENDATIONS ──────────────────────────────────────────────────────────
if clicked:
    recommendations = recommend(selected, df, similarity)

    st.markdown(f"""
    <div class="result-banner">
        Basé sur <strong>{selected}</strong> — voici les 5 films recommandés par l'algorithme
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-header">
      <div class="section-title">RECOMMANDATIONS</div>
    </div>
    <div class="poster-scroll">
    """, unsafe_allow_html=True)

    rec_cols = st.columns(5)
    for i, title in enumerate(recommendations):
        details = fetch_details(title)
        with rec_cols[i]:
            if details["poster"]:
                st.image(details["poster"], use_container_width=True)
            else:
                st.markdown('<div style="aspect-ratio:2/3;background:rgba(255,255,255,0.05);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:2rem;">🎬</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="movie-label">{title}</div>
            <div class="movie-rating-small">★ {details['rating']} · {details['year']}</div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  <div class="footer-logo">CINEMATCH</div>
  <div class="footer-r">Adam El Ouarga · Portfolio Data Science · 2025</div>
</div>
""", unsafe_allow_html=True)