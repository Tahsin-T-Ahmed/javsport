from datetime import datetime
from src.components import sport_wagers_page
from src.data_collection.data_maps import RequiredFileMap
from src.services.get_moneyline import get_moneyline
from src.services.get_ncaab_efficiency import get_ncaab_efficiency

sport_wagers_page.render(
    timestamp=datetime.now(),
    sport_name="NCAAB",
    sport_subheader="College Basketball",
    sport_icon=":material/sports_basketball:",
    schedule_url="https://www.teamrankings.com/ncb/schedules/season/?week=0",
    leaderboard_urls_dict=dict(
        field_goals_attempted_per_game="https://www.teamrankings.com/ncaa-basketball/stat/field-goals-attempted-per-game",
        field_goals_made_per_game="https://www.teamrankings.com/ncaa-basketball/stat/field-goals-made-per-game",
        free_throws_made_per_game="https://www.teamrankings.com/ncaa-basketball/stat/free-throws-made-per-game",
        offensive_rebounds_per_game="https://www.teamrankings.com/ncaa-basketball/stat/offensive-rebounds-per-game",
        opponent_defensive_rebounds_per_game="https://www.teamrankings.com/ncaa-basketball/stat/opponent-defensive-rebounds-per-game",
        turnovers_per_game="https://www.teamrankings.com/ncaa-basketball/stat/turnovers-per-game"
    ),
    win_trends_url="https://www.teamrankings.com/ncb/trends/win_trends/",
    team_roster_url="https://www.teamrankings.com/ncb/teams/",
    required_files_list=[
        RequiredFileMap(
            file_label="Odds",
            file_key="market_odds",
            file_type="mhtml",
            source_url="https://www.teamrankings.com/ncb/odds/",
            file_parser=get_moneyline,
            guide_type="webpage"
        ),
        RequiredFileMap(
            file_label="Efficiency",
            file_key="efficiency",
            file_type="csv",
            source_url="https://kenpom.com/summary.php",
            file_parser=get_ncaab_efficiency,
            guide_type="spreadsheet"
        )
    ]
)