import streamlit as st
import pandas as pd
from pathlib import Path


# -----------------------------------------
# PAGE SETUP
# -----------------------------------------

st.set_page_config(
    page_title="Carillon Library Search",
    layout="wide"
)
st.markdown("""
    <style>
        /* Reduce top whitespace */
        .block-container {
            padding-top: 3rem !important;
            padding-bottom: 0rem !important;
            padding-left: 3rem !important;
            padding-right: 3rem !important;
            max-width: 100% !important;
        }
        
        /* Reduce Streamlit header height */
        header[data-testid="stHeader"] {
            height: 0rem !important;
            background: transparent !important;
        }
        
        /* Remove extra top space */
        div[data-testid="stAppViewBlockContainer"] {
            padding-top: 0rem !important;
        }
        
        /* Adjust title spacing */
        h1 {
            margin-top: 0rem !important;
            padding-top: 0rem !important;
            margin-bottom: 0.5rem !important;
            font-size: 30px !important;
        }

        div[data-testid="stVerticalBlock"] {
            gap: 0.15rem !important;
        }

        div[data-testid="stHorizontalBlock"] {
            gap: 0.75rem !important;
        }

        h1 {
            margin-top: 0rem !important;
            margin-bottom: 0.5rem !important;
            font-size: 30px !important;
        }

        h2, h3 {
            margin-top: 0.3rem !important;
            margin-bottom: 0.3rem !important;
        }

        div[data-testid="stWidgetLabel"] {
            margin-bottom: -0.3rem !important;
        }

        div[data-testid="stMarkdownContainer"] p {
            margin-bottom: 0.1rem !important;
            margin-top: 0.1rem !important;
        }

        div[data-testid="stSlider"] {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
        }

        div[data-testid="stCheckbox"],
        div[data-testid="stToggle"] {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
        }

        hr {
            margin-top: 0.4rem !important;
            margin-bottom: 0.4rem !important;
        }


        div[data-testid="stToggle"] button[aria-checked="true"] {
            background-color: #800000 !important;
            border-color: #800000 !important;
        }
        div[data-testid="stCheckbox"] input:checked + div {
            # background-color: #800000 !important;
            border-color: #800000 !important;
        }
        div[data-testid="stRadio"] label:has(input:checked) > div:first-child {
            background-color: #800000 !important;
            border-color: #800000 !important;
        }


        /* Focus border for text inputs */
        div[data-baseweb="input"]:focus-within {
            border-color: #800000 !important;
            box-shadow: 0 0 0 1px #800000 !important;
        }
        
        /* Focus border for selectboxes */
        div[data-baseweb="select"]:focus-within > div {
            border-color: #800000 !important;
            box-shadow: 0 0 0 1px #800000 !important;
        }
        
        /* Focus outline for checkboxes */
        div[data-testid="stCheckbox"] input:focus-visible + div {
            outline: 2px solid #800000 !important;
        }
        
        /* Focus outline for buttons */
        button:focus-visible {
            outline: 2px solid #800000 !important;
            box-shadow: 0 0 0 1px #800000 !important;
        }
    </style>
""", unsafe_allow_html=True)


hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    [data-testid="stToolbar"] {visibility: hidden !important;}    
    /* Hides the bottom-right red "Hosted with Streamlit" badge */
    .viewerBadge_container__1QSob,
    .styles_viewerBadge__1yB5_,
    .viewerBadge_link__1S137,
    .viewerBadge_text__1JaDK,
    [class^="viewerBadge_"] {
        display: none !important;
    }
    </style>
    """
st.markdown(hide_st_style, unsafe_allow_html=True)
# -----------------------------------------
# TITLE
# -----------------------------------------

st.title("Carillon Library Search")


# -----------------------------------------
# LOAD DATA
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent

csv_path = BASE_DIR / "Processed_Carillon_Library.csv"

df = pd.read_csv(csv_path)


# -----------------------------------------
# CLEAN DATA
# -----------------------------------------

categorical_columns = [
    "style",
    "style_sub",
    "style_intermediate",
    "region",
    "region_sub",
    "composer",
    "arranger",
    "piece_type"
]

for col in categorical_columns:
    if col in df.columns:
        df[col] = df[col].fillna("").astype(str).str.strip()


if "duet" in df.columns:
    df["duet"] = df["duet"].fillna(' ')


if "pages" in df.columns:
    df["pages"] = pd.to_numeric(
        df["pages"], errors="coerce"
    )


# -----------------------------------------
# FILTERS
# -----------------------------------------

# -----------------------------------------
# ROW 1: PIECE TYPE, DUET, PAGES
# -----------------------------------------

c1, c2 = st.columns([5, 4])

with c1:
    piece_type_filter = st.radio(
        "Piece Type",
        ["All", "Hymn/Traditional", "For Carillon", "Arrangement",],
        horizontal=True
    )

with c2:
    duet_filter = st.radio(
        "Duet",
        ["All", "Duets", "Non-duets"],
        horizontal=True,
        index=0
    )



# -----------------------------------------
# ROW 2: GENRE, REGION, SUBREGION
# -----------------------------------------

# -----------------------------------------
# ROW 2: GENRE, SUBGENRE, REGION, SUBREGION
# -----------------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    selected_genre = st.selectbox(
        "Genre",
        ["All", "Classical", "Popular", "Unknown"]
    )

with c2:

    # Get available subgenres based on selected genre
    if selected_genre == "All":
        available_subgenres = sorted(
            [x for x in df["style_intermediate"].unique() if x]
        )

    else:
        available_subgenres = sorted(
            df.loc[
                df["style"] == selected_genre,
                "style_intermediate"
            ].dropna().unique()
        )

        available_subgenres = [
            x for x in available_subgenres if x
        ]

    selected_subgenre = st.selectbox(
        "Subgenre",
        ["All"] + available_subgenres
    )


with c3:
    selected_region = st.selectbox(
        "Region",
        ["All"] + sorted(
            [x for x in df["region"].unique() if x]
        )
    )


with c4:

    # Get available subregions based on selected region
    if selected_region == "All":
        available_subregions = sorted(
            [x for x in df["region_sub"].unique() if x]
        )

    else:
        available_subregions = sorted(
            df.loc[
                df["region"] == selected_region,
                "region_sub"
            ].dropna().unique()
        )

        available_subregions = [
            x for x in available_subregions if x
        ]

    selected_subregion = st.selectbox(
        "Subregion",
        ["All"] + available_subregions
    )
    
# c1, c2, c3 = st.columns(3)

# with c1:
#     selected_genre = st.selectbox(
#         "Genre",
#         ["All", "Classical", "Popular", "Unknown"]
#     )

# with c2:
#     selected_region = st.selectbox(
#         "Region",
#         ["All"] + sorted(
#             [x for x in df["region"].unique() if x]
#         )
#     )

# with c3:
#     selected_subregion = st.selectbox(
#         "Subregion",
#         ["All"] + sorted(
#             [x for x in df["region_sub"].unique() if x]
#         )
#     )


# -----------------------------------------
# ROW 3: TITLE, COMPOSER AND ARRANGER
# -----------------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    title_search = st.text_input(
        "Title",
        placeholder="Filter by title..."
    )

with c2:
    composer_search = st.text_input(
        "Composer",
        placeholder="Filter by composer..."
    )

with c3:
    arranger_search = st.text_input(
        "Arranger",
        placeholder="Filter by arranger..."
    )

with c4:
    book_search = st.text_input(
        "Book",
        placeholder="Filter by book..."
    )
    
# -----------------------------------------
# APPLY FILTERS
# -----------------------------------------

filtered_df = df.copy()


# PIECE TYPE

if piece_type_filter != "All":
    filtered_df = filtered_df[
        filtered_df["piece_type"].str.strip().str.lower()
        == piece_type_filter.strip().lower()
    ]

# GENRE
if selected_genre != "All":
    filtered_df = filtered_df[
        filtered_df["style"] == selected_genre
    ]

# SUBGENRE
if selected_subgenre != "All":
    filtered_df = filtered_df[
        filtered_df["style_intermediate"] == selected_subgenre
    ]
    
# REGION

if selected_region != "All":
    filtered_df = filtered_df[
    filtered_df["region"] == selected_region
    ]


# SUBREGION
if selected_subregion != "All":
    filtered_df = filtered_df[
    filtered_df["region_sub"] == selected_subregion
    ]



# TITLE

if title_search.strip():
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(
            title_search,
            case=False,
            na=False,
            regex=False
        )
    ]
    
# COMPOSER

if composer_search.strip():

    filtered_df = filtered_df[
        filtered_df["composer"].str.contains(
            composer_search,
            case=False,
            na=False,
            regex=False
        )
    ]


# ARRANGER

if arranger_search.strip():

    filtered_df = filtered_df[
        filtered_df["arranger"].str.contains(
            arranger_search,
            case=False,
            na=False,
            regex=False
        )
    ]


# BOOK
if book_search.strip():
    filtered_df = filtered_df[
        filtered_df["book"].astype(str).str.contains(
            book_search,
            case=False,
            na=False,
            regex=False
        )
    ]
    
# DUET
non_duet_values = ["", " ", "n", "no"]
duet_mask = ~filtered_df["duet"].astype(str).str.strip().str.lower().isin(non_duet_values)

if duet_filter == "Duets":
    filtered_df = filtered_df[duet_mask]

elif duet_filter == "Non-duets":
    filtered_df = filtered_df[~duet_mask]

# if duet_filter == "Duets":

#     filtered_df = filtered_df[
#         filtered_df["duet"].astype(str).str.lower().isin(
#             ["true", "1", "yes"]
#         )
#     ]

# elif duet_filter == "Non-duets":

#     filtered_df = filtered_df[
#         ~filtered_df["duet"].astype(str).str.lower().isin(
#             ["true", "1", "yes"]
#         )
#     ]


# -----------------------------------------
# RESULTS
# -----------------------------------------
st.divider()

st.markdown(
    f"""
    <div style="margin-bottom: 20px; margin-top: 20px">
        <span style="font-size: 20px;">
        Library Results: 
            <b>{len(filtered_df):,}</b> compositions,
            <b>{filtered_df['composer'].replace('', pd.NA).nunique():,}</b> unique composers
        </span>
    </div>
    """,
    unsafe_allow_html=True
)



# -----------------------------------------
# DISPLAY TABLE
# -----------------------------------------

columns_to_show = [
    "title",
    "composer",
    "arranger",
    # "style",
    # "style_sub",
    "style_full",
    "region",
    "region_sub",
    "pages",
    "duet",
    "book", 
    "piece_type" 
]

columns_to_show = [
    col for col in columns_to_show
    if col in filtered_df.columns
]

st.dataframe(
    filtered_df[columns_to_show].reset_index(drop=True),
    hide_index=True,
    # width=900,
    use_container_width=True,
    height=700
)

