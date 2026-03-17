from sqlalchemy import create_engine,text
import pandas as pd
from logger import log_event
import os 


class Dal:

    def __init__(self):
        try:
            db_url = os.getenv("DB_URL")
            self.engine = create_engine(db_url)
            log_event("info","connect to db")
        except Exception as e:
            log_event("error","connected to db faild")
            raise e

    #1
    def get_all_target_with_priorty_1_or_2(self):
        with self.engine.connect() as conn:
            query = "SELECT entity_id,target_name,priority_level from targets where priority_level = 1 or priority_level = 2"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")
    
    #2
    def get_the_count_of_signal_type(self):
        with self.engine.connect() as conn:
            query = "SELECT signal_type,count(signal_type) FROM intel_signals GROUP BY signal_type ORDER BY count(signal_type) DESC"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")
    
    #3
    def get_the_top_3_unknow_entity_id(self):
        with self.engine.connect() as conn:
            query = "SELECT entity_id,count(entity_id) from intel_signals where priority_level = 99 GROUP BY entity_id ORDER BY count(entity_id) DESC LIMIT 3"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")    

    #4  
    def get_entities_that_movment_at_night(self):
        with self.engine.connect() as conn:
            query = """SELECT entity_id FROM (
                    SELECT entity_id , SUM(distance_from_last) as res,day from(
                    SELECT entity_id,distance_from_last,DAY(timestamp)as day, HOUR(timestamp) as hour FROM intel_signals order by entity_id ,timestamp) as a 
                    where hour > 8 and hour < 20
                    GROUP BY entity_id, day 
                    HAVING res = 0 ) as b  
                    where entity_id in (
                    SELECT entity_id from (
                    SELECT entity_id ,SUM(distance_from_last) as res,day from(
                    SELECT entity_id,distance_from_last,DAY(timestamp)as day, HOUR(timestamp) as hour FROM intel_signals
                    order by entity_id ,timestamp) as a 
                    where hour > 20 or hour < 8
                    GROUP BY entity_id, day 
                    HAVING res > 10 ) as b)"""
            df = pd.read_sql(query,conn)
            return df.to_dict("records")
    
    #5
    def targat_movment_by_id(self,entity_id):
        with self.engine.connect() as conn:
            query = text("SELECT reported_lat,reported_lon FROM intel_signals where entity_id =:entity_id ORDER BY timestamp")
            df = pd.read_sql(query,conn,params={"entity_id":entity_id})
            dict_of_data = df.to_dict("split")
            list_of_tuples = []
            for i in dict_of_data["data"]:
                list_of_tuples.append(tuple(i))
            return list_of_tuples