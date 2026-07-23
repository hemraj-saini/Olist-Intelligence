from sqlalchemy import create_engine
import pandas as pd

def data_load():
        engine = create_engine(
                "mysql+mysqlconnector://root:Hemraj76@localhost:3306/olist_Brazilian_ECommerce"
        )

        query='''

                SELECT
                    oi.freight_value,                         -- target
                    oi.price,
                    p.product_weight_g,
                    (p.product_length_cm * p.product_height_cm * p.product_width_cm) AS product_volume_cm3,
                    p.product_category_name,
                    p.product_description_lenght,

                	p.product_length_cm,

                	p.product_height_cm,

                	p.product_width_cm,
                	o.order_purchase_timestamp,
                    c.customer_state,
                    s.seller_state,
                    cg.latitude  AS customer_lat,
                    cg.longitude AS customer_lng,
                    sg.latitude  AS seller_lat,
                    sg.longitude AS seller_lng
            
                FROM order_item oi
                INNER JOIN products p  ON oi.product_id = p.product_id
                INNER JOIN orders o    ON oi.order_id   = o.order_id
                INNER JOIN customers c ON o.customer_id = c.customer_id
                INNER JOIN sellers s   ON oi.seller_id  = s.seller_id
                LEFT JOIN geo cg ON c.customer_zip_code_prefix = cg.geolocation_zip_code_prefix
                LEFT JOIN geo sg ON s.seller_zip_code_prefix   = sg.geolocation_zip_code_prefix;
        '''
        
        df=pd.read_sql(query,engine)

        return df
        
def split_data():
        pass

def save_processed_data():
        pass

