from kumoai.experimental.rfm import KumoRFM
import kumoai.experimental.rfm as rfm
from loguru import logger
import pandas as pd

def init_connection():
    from config import config
    # load in apikey
    rfm.init(api_key=config.kumo_api_key)






def load_data():
    stat_cast_data = pd.read_csv("data/statcast.csv")
    player_info_clean = pd.read_csv("data/player_info.csv")
    return stat_cast_data, player_info_clean

def create_graph(stat_cast_data, player_info_clean):
    #table for statcast data
    statcast_table = rfm.LocalTable(
        stat_cast_data,
        name="statcast",
        primary_key="game_pk",
        time_column="game_date"
    )

    #table for player info
    player_info = rfm.LocalTable(player_info_clean, name="player_info").infer_metadata()

    ## create graphs and links
    exclude = ['player_id', 'game_pk']  # put any column names you want to skip
    num_cols = [col for col in stat_cast_data.select_dtypes(include=['number']).columns if col not in exclude]

    tables = {
        'statcast': statcast_table,
        #'player_info': player_info,
        #'team_info': team_info
    }

    #set numerical columns
    for name, df in tables.items():
    #df.primary_key = 'player_id'
        for col in num_cols:

            df[col].stype = 'numerical'

    player_info.primary_key = "player_id"
    #team_info.primary_key = "team_id"

    # no date column
    player_info.time_column =None
   # logger.info(f"metadata: {statcast_table.metadata}")
    graph = rfm.LocalGraph(tables=[
    statcast_table,
    player_info,
    ])
    graph.link(src_table="statcast", fkey="player_id", dst_table="player_info");

    return graph

def convert_names_to_ids(names: list[str]):
    _, player_info = load_data()

    # Normalize player names (strip, lowercase)
    player_info["search_name"] = (
        player_info["first_name"].str.lower().str.strip() + " " +
        player_info["last_name"].str.lower().str.strip()
    )
    
    matches = player_info[player_info["search_name"].isin([n.lower().strip() for n in names])]
    return matches.to_dict(orient="records")


def predict_ba(player_ids: tuple[int], days: int):
    init_connection()
    stat_cast_data, player_info = load_data()
    graph = create_graph(stat_cast_data, player_info)
    model = rfm.KumoRFM(graph)
    result = model.predict( f"""
        PREDICT avg(statcast.ba, 0, {days}, days)
        FOR player_info.player_id IN {player_ids}
        WHERE player_info.Position != 'SP'
        """)
    return result

def predict_strikeouts(player_ids: tuple[int], days: int):
    init_connection()
    stat_cast_data, player_info = load_data()
    graph = create_graph(stat_cast_data, player_info)
    model = rfm.KumoRFM(graph)
    result = model.predict( f"""
        PREDICT count(statcast.so, 0, {days}, days)
        FOR player_info.player_id IN {player_ids}
        WHERE player_info.Position != 'SP'
        """)
    return result



if __name__ == "__main__":
    init_connection()

    print(convert_names_to_ids(["mike trout", "mookie betts"]))


