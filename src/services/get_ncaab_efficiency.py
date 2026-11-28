from src.data_collection.builders.make_kenpom_table import make_kenpom_table
from src.data_collection.data_maps import DataFrameMap
from streamlit.typing import UploadedFile

def get_ncaab_efficiency(
    file: UploadedFile,
    **kwargs
) -> DataFrameMap:
    table_map = make_kenpom_table(file)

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