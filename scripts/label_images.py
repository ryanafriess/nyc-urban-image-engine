from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

from src.ingestion.mapillary import get_image_url
from src.storage.remote import load_image


DATA_DIR = Path("data/evaluation")
LABELS_PATH = DATA_DIR / "labels.csv"
LABEL_OPTIONS = {
    3: "Same building and similar perspective",
    2: "Recognizable shared architecture",
    1: "Same location, changed architecture",
    0: "Incorrect match",
    -1: "Unable to determine"
}

@st.cache_data(max_entries=8, ttl=600, persist=None)
def retrieve_image(source_id: str, image_url: str | None = None):
    """Retrieve an image and temporarily cache it in memory."""

    if image_url is None:
        image_url = get_image_url(source_id)
    with load_image(image_url) as image:
        return np.array(image)


def main():
    st.set_page_config(
        page_title="NYC Image Labeling",
        layout="wide"
    )
    st.title("NYC Urban Image Engine — Manual Labeling Interface")

    queries = pd.read_csv(
        DATA_DIR / "queries.csv",
        dtype={"source_id": str}
    )

    candidates = pd.read_csv(
        DATA_DIR / "candidates.csv",
        dtype={"source_id": str}
    )

    labels = pd.read_csv(LABELS_PATH)
    labels["notes"] = labels["notes"].fillna("")
    labels["relevance"] = labels["relevance"].astype("Int64")

    total = len(labels)
    reviewed = labels["relevance"].notna().sum()
    st.progress(reviewed / total if total else 0.0)
    st.write(f"Reviewed {reviewed} of {total} pairs")

    pending = labels[labels["relevance"].isna()]
    if pending.empty:
        st.success("All image pairs have been reviewed!")
        return

    query_id = pending.iloc[0]["query_image_id"]
    pending = pending[
        pending["query_image_id"] == query_id
    ].sample(frac=1, random_state=42)

    row_index = pending.index[0]
    row = labels.loc[row_index]

    query = queries[queries["image_id"] == row["query_image_id"]].iloc[0]
    candidate = candidates[(candidates["query_image_id"] == row["query_image_id"]) & (candidates["candidate_image_id"] == row["candidate_image_id"])].iloc[0]

    try:
        historical_image = retrieve_image(
            query["source_id"],
            query["image_url"]
        )

        modern_image = retrieve_image(
            candidate["source_id"]
        )
    except Exception as e:
        st.error(f"Unable to load photograph: {e}")
        st.button("Retry")
        return
    
    left, right = st.columns(2)

    with left:
        st.subheader("Historical Photograph")
        st.image(historical_image)
        st.write(query["description"])
        st.caption(f"Year: {query['capture_year']}")
        st.caption(str(query["credit"]))

    with right:
        st.subheader("Modern Photograph")
        st.image(modern_image)
        st.caption(f"Year: {candidate['capture_year']}")
        st.caption(str(candidate["credit"]))

    with st.form(key=f"annotation_{row_index}"):
        relevance = st.radio(
            "How closely do these photographs match?",
            options=list(LABEL_OPTIONS.keys()),
            format_func=lambda x: f"{x} — {LABEL_OPTIONS[x]}",
            index=None
        )

        notes = st.text_area("Optional observations")
        submitted = st.form_submit_button("Save and Next")

    if submitted:
        if relevance is None:
            st.warning("Please select a relevance label.")
        else:
            labels.at[row_index, "relevance"] = relevance
            labels.at[row_index, "notes"] = notes

            temp_path = LABELS_PATH.with_suffix(".tmp")
            labels.to_csv(temp_path, index=False)
            temp_path.replace(LABELS_PATH)

            st.rerun()


if __name__ == "__main__":
    main()