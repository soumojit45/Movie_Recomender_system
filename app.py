import streamlit as st
import pickle as pk
import gdown
import os

# ---------- Page Config ----------
st.set_page_config(page_title="🎬 Movie Recommender", page_icon="🎥", layout="centered")

# ---------- Custom CSS ----------
st.markdown("""
<style>
body {
    background-color: #0E1117;
    color: #FAFAFA;
    font-family: 'Poppins', sans-serif;
}
div.stButton > button {
    background-color: #FF4B4B;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 1em;
}
div.stButton > button:hover {
    background-color: #FF1E1E;
}
h1, h2, h3 {
    text-align: center;
    color: #F9CB40;
}
</style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.title("🎬 Movie Recommender System")
st.write("### Type a movie name and get similar recommendations!")

# ---------- FIXED Google Drive Direct Links ----------
MODEL_URL = "https://drive.google.com/uc?id=1_lgrpSMfOel1VoZ8lqWiUVRMANq7I6nt"
VECTOR_URL = "https://drive.google.com/uc?id=1-oxrU8VD4veHCOyCCPBII_-UMmpNPoY8"

# ---------- Download files safely ----------
def download_file(url, output):
    if not os.path.exists(output):
        gdown.download(url, output, quiet=False, fuzzy=True)

download_file(MODEL_URL, "movi_recomender.pkl")
download_file(VECTOR_URL, "all_vector.pkl")

# ---------- Validate file (VERY IMPORTANT) ----------
if os.path.getsize("all_vector.pkl") < 1000000:
    st.error("❌ Vector file not downloaded correctly. Check Google Drive link.")
    st.stop()

# ---------- Load files ----------
@st.cache_resource
def load_data():
    model = pk.load(open('movi_recomender.pkl','rb'))
    all_vector = pk.load(open('all_vector.pkl','rb'))
    return model, all_vector

model, all_vector = load_data()

# ---------- Input ----------
movie_name = st.text_input("🎥 Enter Movie Name", placeholder="e.g. Inception")

# ---------- Recommendation Function ----------
def recommend(m):
    try:
        idx = model[model['title'] == m].index[0]
    except:
        return []

    movie_sim = all_vector[idx]
    movie_list_idx = sorted(
        list(enumerate(movie_sim)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    return [model.iloc[i[0]]['title'] for i in movie_list_idx]

# ---------- Button ----------
if st.button("🔍 Recommend"):
    if movie_name.strip() == "":
        st.error("Please enter a movie name.")
    else:
        recommendations = recommend(movie_name)
        if not recommendations:
            st.warning("Movie not found or no recommendations available.")
        else:
            st.subheader("✨ Top 5 Recommendations:")
            for i, m in enumerate(recommendations, 1):
                st.markdown(f"**{i}. {m}** 🎞️")

# ---------- Footer ----------
st.markdown("---")