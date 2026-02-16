import streamlit as st

# Page Settings
st.set_page_config(
    page_title="Mood Music App",
    page_icon="🎵",
    layout="centered"
)

# Title
st.title("🎵 Mood Based Music Recommendation System")
st.write("Select your mood and get song recommendations!")

# Mood dictionary
mood_songs = {
    "Happy 😊": [
        "Happy - Pharrell Williams",
        "Can’t Stop the Feeling - Justin Timberlake",
        "Uptown Funk - Bruno Mars"
    ],
    "Sad 😢": [
        "Let Her Go - Passenger",
        "Someone Like You - Adele",
        "Fix You - Coldplay"
    ],
    "Angry 😡": [
        "Believer - Imagine Dragons",
        "Stronger - Kanye West",
        "Thunder - Imagine Dragons"
    ],
    "Stressed 😩": [
        "Weightless - Marconi Union",
        "Sunflower - Post Malone",
        "Perfect - Ed Sheeran"
    ]
}

# Dropdown selection
selected_mood = st.selectbox(
    "Choose your mood:",
    list(mood_songs.keys())
)

# Button
if st.button("🎧 Recommend Songs"):
    st.success(f"Here are songs for {selected_mood}:")
    
    for song in mood_songs[selected_mood]:
        st.write("🎶", song)

st.markdown("---")
st.caption("Built using Python & Streamlit ❤️")
