import streamlit as st
import pandas as pd

# ==============================
# Import from your core file
# ==============================
from movie_recommendation_engine import (
    movies,
    recommend_cf,
    recommend_content,
    get_trending_movies
)

# ==============================
# Page Config (matches UI image)
# ==============================
st.set_page_config(
    page_title="Movie Recommendation System",
    layout="wide"
)

# ==============================
# Main Header
# ==============================
st.title("🎬 Movie Recommendation System")
st.write("Personalized movie recommendations using Machine Learning")

# ==============================
# Sidebar (Blue Panel in Image)
# ==============================
st.sidebar.header("Choose Recommendation Type")

option = st.sidebar.radio(
    "",
    (
        "Collaborative Filtering (User-based)",
        "Content-Based Filtering",
        "Trending Movies"
    )
)

# ==============================
# Collaborative Filtering UI
# ==============================
if option == "Collaborative Filtering (User-based)":
    st.subheader("👥 User-Based Collaborative Filtering")

    col1, col2 = st.columns([1, 2])

    with col1:
        user_id = st.number_input(
            "Enter User ID",
            min_value=1,
            step=1,
            value=15
        )

    with col2:
        n = st.slider(
            "Number of Recommendations",
            5, 20, 10
        )

    if st.button("Get Recommendations"):
        try:
            result = recommend_cf(user_id, n)

            st.markdown("### ⭐ Recommended Movies")
            st.dataframe(
                result[["title", "genres"]],
                use_container_width=True
            )

        except KeyError:
            st.error("❌ User ID not found in dataset")

# ==============================
# Content-Based Filtering UI
# ==============================
elif option == "Content-Based Filtering":
    st.subheader("🎯 Content-Based Filtering")

    movie_title = st.selectbox(
        "Select a Movie",
        movies["title"].values
    )

    n = st.slider(
        "Number of Similar Movies",
        5, 20, 10
    )

    if st.button("Recommend Similar Movies"):
        result = recommend_content(movie_title, n)

        st.markdown("### 🎬 Similar Movies")
        st.dataframe(
            result,
            use_container_width=True
        )

# ==============================
# Trending Movies UI
# ==============================
else:
    st.subheader("🔥 Trending Movies")

    n = st.slider(
        "Number of Movies",
        5, 20, 10
    )

    if st.button("Show Trending Movies"):
        result = get_trending_movies(n)

        st.markdown("### 📈 Top Trending Movies")
        st.dataframe(
            result,
            use_container_width=True
        )
