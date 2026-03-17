from sqlalchemy import create_engine
import pandas as pd


class Dal:

    def __init__(self):
        db_url = "mysql+pymysql://root:root@localhost/digital_hunter"
        self.engine = create_engine(db_url)

    def get_all_target_with_priorty_1_or_2(self):
        with self.engine.connect() as conn:
            query = "SELECT entity_id,target_name,priority_level from targets where priority_level = 1 or priority_level = 2"
            df = pd.read_sql(query,conn)
            print(df)
    
    def get_the_count_of_signal_type(self):
        with self.engine.connect() as conn:
            query = "SELECT signal_type,count(signal_type) FROM intel_signals GROUP BY signal_type ORDER BY count(signal_type) DESC"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")
    
    
    def get_the_top_3_unknow_entity_id(self):
        with self.engine.connect() as conn:
            query = "SELECT entity_id,count(entity_id) from intel_signals where priority_level = 99 GROUP BY entity_id ORDER BY count(entity_id) DESC LIMIT 3"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")    
        
    def get_entities_that_movment_at_night(self):
        with self.engine.connect() as conn:
            # query = "SELECT entity_id,reported_lat,reported_lon,timestamp FROM intel_signals order by entity_id ,timestamp"
            df = pd.read_sql(query,conn)
            return df.to_dict("records")
    
