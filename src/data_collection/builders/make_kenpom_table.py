from src.data_collection.data_maps import DataFrameMap
from src.data_collection.parsers.scan_kenpom_table import scan_kenpom_table
from streamlit.typing import UploadedFile

def make_kenpom_table(
    file: UploadedFile
) -> DataFrameMap:
    kenpom_map = scan_kenpom_table(file)

    if kenpom_map["error"]:
        return DataFrameMap(
            error=kenpom_map["error"],
            content=None
        )

    kenpom_df = kenpom_map["content"]

    kenpom_df.dropna(
        inplace=True
    )

    return DataFrameMap(
        error=None,
        content=kenpom_df
    )