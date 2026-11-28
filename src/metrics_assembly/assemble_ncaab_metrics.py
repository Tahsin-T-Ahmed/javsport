import pandas as pd
from src.data_collection.data_maps import DataFrameMap

def assemble_ncaab_metrics(
    team_names_dict: dict,
    team_b_is_home: bool,
    leaderboards_dict: dict[str, pd.DataFrame],
    uploaded_files_dict: dict[str, pd.DataFrame]
) -> DataFrameMap:
    metrics = pd.DataFrame()

    for team_key, team_name in team_names_dict.items():
        team_column_key = f"TEAM {team_key.upper()}"

        metrics.loc["team_name", team_column_key] = team_name

        for leaderboard_key, leaderboard in leaderboards_dict.items():
            team_row = leaderboard[team_name == leaderboard["TEAM NAME"]]

            if "win_trends" == leaderboard_key:
                team_total_games = team_row[["WINS", "LOSSES", "TIES"]].sum().sum()
                metrics.loc["total_games", team_column_key] = str(team_total_games)
                continue

            target_column = "AWAY"
            if "b" == team_key and team_b_is_home:
                target_column = "HOME"
                
            metrics.loc[leaderboard_key, team_column_key] = str(team_row[target_column].item())

        
        efficiency_df = uploaded_files_dict["efficiency"]

        off_eff = efficiency_df.loc[
            team_name == efficiency_df["TEAM TR NAME"],
            "OFFENSIVE RATING"
        ].item()

        def_eff = efficiency_df.loc[
            team_name == efficiency_df["TEAM TR NAME"],
            "DEFENSIVE RATING"
        ].item()

        metrics.loc["special_offense", team_column_key] = str(off_eff)
        metrics.loc["special_defense", team_column_key] = str(0 - float(def_eff))

    return DataFrameMap(
        error=None,
        content=metrics
    )
    