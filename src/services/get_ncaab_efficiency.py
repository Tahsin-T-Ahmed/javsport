from src.data_collection.data_maps import DataFrameMap
from src.data_collection.parsers.scan_kenpom_table import scan_kenpom_table
from streamlit.typing import UploadedFile

def get_ncaab_efficiency(
    file: UploadedFile
) -> DataFrameMap:
    table_map = scan_kenpom_table(file)

    if table_map["error"]:
        return DataFrameMap(
            error=table_map["error"],
            content=None
        )

    table = table_map["content"]

    return DataFrameMap(
        error=None,
        content=table
    )