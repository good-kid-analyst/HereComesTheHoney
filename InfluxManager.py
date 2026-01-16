import datetime
import random
import influxdb_client
from influxdb_client import Point, WritePrecision, WriteOptions
from influxdb_client.client.write_api import SYNCHRONOUS
import polars as pl
from Settings import Settings


class InfluxManager:
    def __init__(self):
        self.settings = Settings()
        self.influx_config = self.settings.influxdb_client
        self.client = influxdb_client.InfluxDBClient(url=self.influx_config.url.encoded_string(),
                                                      token=self.influx_config.token.get_secret_value(),
                                                      org=self.influx_config.org)
        print(self.influx_config)

    def simulate_packet(self):
        hive_id = "arnia_01"
        temp = 35.0 + random.uniform(-0.5, 0.5)
        weight = 24.5

        point = (
            Point("hive_status")
            .tag("hive_id", hive_id)
            .field("temperature", temp)
            .field("weight", weight)
            .time(datetime.datetime.now(datetime.UTC), WritePrecision.NS)
        )
        write_api = self.client.write_api(write_options=SYNCHRONOUS)
        write_api.write(org=self.influx_config.org,
                        bucket="sensor_data",
                        record=point)
        print(f"Dato scritto: {hive_id} -> D: {datetime.now()} T:{temp:.2f} W:{weight}")

    def read_from_hive(self, hive_id):
        query_api = self.client.query_api()

        # Flux Query (Il linguaggio di InfluxDB)
        # Prende i dati degli ultimi 10 minuti, filtra per measurement
        query = f'''
            from(bucket: "sensor_data")
              |> range(start: -600m)
              |> filter(fn: (r) => r._measurement == "hive_status" and r.hive_id == "{hive_id}")
              |> pivot(rowKey:["_time"], columnKey: ["_field"], valueColumn: "_value")
            '''

        # Influx Client restituisce un Pandas DataFrame o un iteratore.
        # Polars può convertire al volo.
        df_pandas = query_api.query_data_frame(org=self.influx_config.org, query=query)

        # Converti in Polars e pulisci
        if not df_pandas.empty:
            print(df_pandas)
            df = pl.from_pandas(df_pandas).drop(["result", "table", "_start", "_stop"])
            print("\n--- Analisi Polars ---")
            print(df.select(["_time", "hive_id", "temperature", "weight"]))
        else:
            print("Nessun dato trovato.")


if __name__ == '__main__':
    InfluxManager().read_from_hive("arnia_01")
