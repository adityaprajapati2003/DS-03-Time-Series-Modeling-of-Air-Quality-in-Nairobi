import pandas as pd
from pymongo import MongoClient

def wrangle_data(db, collection, host, port = 27017):

    client = MongoClient(f"mongodb://{host}:{port}")
    return(
        pd.DataFrame(list(
            client[db][collection]
            .find({"value_type": "P2"},
                projection = {"value": 1, "timestamp": 1, "_id":0})
            .sort("timestamp", 1)
        ))
        .assign(timestamp = lambda x: pd.to_datetime(x["timestamp"]))
        .assign(timestamp = lambda x: x["timestamp"].dt.tz_localize("UTC").dt.tz_convert("Africa/Nairobi"))
        .set_index("timestamp")
        .dropna()
        .sort_index()
        .rename(columns = {"value": "pm25"})
    )
