import numpy as np
import pandas as pd
from src.components import prediction_error_message, table
from src.services.get_team_a_win_chance import get_team_a_win_chance
import streamlit as st

def render(
    sport_key: str,
    match_row: pd.Series,
    match_idx: int,
    leaderboards: dict[str, pd.DataFrame],
    team_roster: pd.DataFrame,
    uploaded_files: dict[str, pd.DataFrame],
    metrics_assembler: callable,
    league_average: float | None = None,
):
    win_trends = leaderboards["win_trends"]

    match_url_full = f"https://www.teamrankings.com{match_row['MATCH URL']}"
    
    team_names = dict(
        a=match_row["TEAM A"],
        b=match_row["TEAM B"]
    )

    team_b_is_home = match_row["TEAM B IS HOME"]

    display_time = (
        st.session_state[sport_key]["schedule"]["display"].loc[
            match_idx, "TIME"
        ]
    )

    team_full_names = dict()
    team_win_trends = dict()

    for team_key, team_name in team_names.items():
        if not any(win_trends["TEAM NAME"].str.contains(team_name)):
            prediction_error_message.render(
                f"{team_name} not found in ROSTER"
            )
            return

        team_record_row = win_trends.loc[
            team_name == win_trends["TEAM NAME"],
            :
        ]
        
        team_trid = team_record_row["TEAM TRID"].item()

        team_full_name = team_roster.loc[
            team_trid == team_roster["TEAM TRID"], 
            "TEAM NAME"
        ]
        if team_full_name.empty:
            team_full_name = team_name
        else:
            team_full_name = team_full_name.item()

        team_full_names[team_key] = team_full_name

        wins = team_record_row["WINS"].astype(int).item()
        losses = team_record_row["LOSSES"].astype(int).item()
        ties = team_record_row["TIES"].astype(int).item()

        team_win_trends[team_key] = f"{wins}W-{losses}L-{ties}T"

    dialog_label = f":red[{match_idx+1}/{st.session_state[sport_key]["schedule"]["data"].shape[0]}:] "
    dialog_label += f":orange[{display_time}] "

    dialog_label += f":violet[{team_full_names['a'] if 'a' in team_full_names else team_names['a']}] "
    dialog_label += f"{'at' if team_b_is_home else 'vs'} "
    dialog_label += f":violet[{team_full_names['b'] if 'b' in team_full_names else team_names['b']}]"
        
    with st.expander(
        label=dialog_label,
        expanded=True,
        type="default"
    ):
        metrics_map = metrics_assembler(
            team_names_dict=team_names,
            team_b_is_home=team_b_is_home,
            leaderboards_dict=leaderboards,
            uploaded_files_dict=uploaded_files
        )

        if metrics_map["error"]:
            prediction_error_message.render(metrics_map["error"])
            return

        metrics_df = metrics_map["content"]

        team_win_chances = dict()

        with st.spinner("Loading Win-Probability..."):
            team_a_win_chance_map = get_team_a_win_chance(
                sport_key=sport_key,
                metrics_df=metrics_df,
                league_average=league_average
            )

            if team_a_win_chance_map["error"]:
                st.error(team_a_win_chance_map["error"])
                return

            team_a_win_chance = team_a_win_chance_map["content"]

        metrics_df.loc["record", "TEAM A"] = team_win_trends["a"]
        metrics_df.loc["record", "TEAM B"] = team_win_trends["b"]

        metrics_display_df = metrics_df.copy()
        metrics_display_df.rename(
            index=lambda row: (
                " ".join([
                    term.capitalize()
                    if term not in ["ip", "siera", "dfei", "ofei", "dave"]
                    else term.upper()
                    for term in row.split("_")
                ])
            ),
            inplace=True
        )

        metrics_display_header = metrics_display_df.iloc[0, :]
        metrics_display_df.columns = metrics_display_header
        metrics_display_df = metrics_display_df.iloc[1:, :]

        try:
            team_win_chances["a"] = float(team_a_win_chance)
        except Exception as e:
            st.write(f":red[{team_a_win_chance}] (not a real number) for :violet[{team_names['a']}]")

            table.render(
                data=metrics_display_df,
                label="Team Stats",
                collapse=True,
                height="content",
                expanded=True
            )

            return
            
        team_win_chances["b"] = 1 - team_win_chances["a"]

        winning_team_key = None

        if team_win_chances["a"] > team_win_chances["b"]:
            winning_team_key = "a"
        elif team_win_chances["b"] > team_win_chances["a"]:
            winning_team_key = "b"
        else:
            prediction_error_message.render(
                f"JavSport thinks this game will be a tie"
            )
            return

        team_odds = dict()
        for team_key, team_name in team_names.items():
            if not any(uploaded_files["market_odds"]["TEAM"].str.contains(team_name)):
                prediction_error_message.render(
                    f"{team_name} not found in ODDS"
                )
                return

            team_odds[team_key] = (
                uploaded_files["market_odds"].loc[
                    team_name == uploaded_files["market_odds"]["TEAM"],
                    "PROBABILITY"
                ]
            )
            if team_odds[team_key].empty:
                prediction_error_message.render(
                    f"{team_name} probability value is EMPTY "
                )
                return
            
            team_odds[team_key] = team_odds[team_key].item()

        st.markdown(
            body=f"##### :orange[:material/trophy:] JavSport thinks :violet[{team_full_names[winning_team_key]}] will win :orange[:material/trophy:]",
            anchors=False
        )

        win_confidence = np.round(team_win_chances[winning_team_key]*100, 2)

        st.write(f":violet[{win_confidence:02.02f}%] confidence")

        market_odds = np.round(team_odds[winning_team_key]*100, 2)
        st.write(f":orange[{market_odds:02.02f}%] on the market")

        edge_raw = (team_win_chances[winning_team_key] - team_odds[winning_team_key])
        edge = np.round(edge_raw*100, 2)

        if np.abs(edge) >= 0.5:
            edge_color = None

            if team_win_chances[winning_team_key] < team_odds[winning_team_key]:
                edge_color = "red"
            else:
                edge_color = "green"

            st.write(f":{edge_color}[{'+' if edge > 0 else ''}{edge}%] difference")
        else:
            st.caption("Predictions are similar")
        
        table.render(
            data=metrics_display_df,
            label="Team Stats",
            collapse=True,
            height="content",
            expanded=False
        )

        if "predictions" not in st.session_state[sport_key]:
            st.session_state[sport_key]["predictions"] = pd.DataFrame()

        pred_df = st.session_state[sport_key]["predictions"]

        pred_df.loc[match_idx, "JAVSPORT PICK"] = team_full_names[winning_team_key]
        pred_df.loc[match_idx, "OPPONENT"] = team_full_names[[key for key in team_full_names if key != winning_team_key][0]]
        pred_df.loc[match_idx, "TIME"] = display_time
        pred_df.loc[match_idx, "CONFIDENCE"] = win_confidence
        pred_df.loc[match_idx, "MARKET ODDS"] = market_odds
        pred_df.loc[match_idx, "EDGE"] = edge
        pred_df.loc[match_idx, "MATCH URL"] = match_url_full
        pred_df.loc[match_idx, "TIMESTAMP"] = match_row["TIME"]

        for stat_name, stat_val in metrics_display_df.iterrows():
            for team_key in team_names:
                team_role = None

                if team_key == winning_team_key:
                    team_role = "PICK"
                else:
                    team_role = "OPP"

                pred_df.loc[
                    match_idx,
                    f"{team_role} {stat_name}".upper()
                ] = stat_val[team_names[team_key]]