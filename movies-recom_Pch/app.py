import pickle
import streamlit as st
import requests

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.header('Movie Recommender System')
movies = pickle.load(open('model/movies.pkl','rb'))
similarity = pickle.load(open('model/similarity.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Search movie:",
    options=movie_list,
    index=None,   # <- ensures nothing is selected by default
    placeholder="Type movie name here"
)

if selected_movie:
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie)


st.markdown(
    """
    <style>
    .stApp {
    background-color: #141414;
    color: #FFFFFF;
}
 h1, h2, h3, h4, h5, h6 {
        color: #E50914;              /* Netflix red */
        text-align: center;
        font-family: 'Arial Black', sans-serif;
    }
     div.stButton > button {
        background-color: #E50914;
        color: white;
        border-radius: 8px;
        padding: 0.5em 1em;
        font-weight: bold;
        border: none;
        cursor: pointer;
    }
    div.stButton > button:hover {
        background-color: #f40612;   /* lighter red on hover */
        color: white;
    }

    .reco-img {
        height: 260px;          /* set a fixed height */
        width: 100%;
        object-fit: cover;      /* crops nicely */
        border-radius: 6px;
    }
        label, .stTextInput label, .stSelectbox label {
        color: white !important;
        font-weight: bold;
    }
     .reco-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 16px;
        margin-top: 20px;
    }
    .reco-card {
        text-align: center;
    }
    .reco-img {
        width: 100%;
        height: auto;
        max-height: 260px;
        object-fit: cover;
        border-radius: 8px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.4);
    }
    .reco-caption {
        text-align: center;
        font-size: 14px;
        margin-top: 6px;
    }
       .stColumns {
        display: flex;
        justify-content: center;
        gap: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Then update your recommendation display:
if st.button("Show Recommendation"):
    if selected_movie:   # Movie is selected
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
        cols = st.columns(len(recommended_movie_names))

        for col, name, poster in zip(cols, recommended_movie_names, recommended_movie_posters):
            with col:
                st.markdown(f"<img src='{poster}' class='reco-img'/>", unsafe_allow_html=True)
                st.markdown(f"<div class='reco-caption'>{name}</div>", unsafe_allow_html=True)
    else:  # No movie selected
        st.warning("⚠️ Please select a movie first before showing recommendations.")
