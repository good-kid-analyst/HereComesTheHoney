from pydantic import Field, AnyHttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class InfluxConnection(BaseSettings):
    url: AnyHttpUrl
    token: SecretStr
    org: str = "HereComesTheHoney"
    bucket: str

    model_config = SettingsConfigDict(
        env_prefix="INFLUX_",
        env_file="config.env",
        extra="ignore",
    )

class Settings(BaseSettings):
    env: str = "TEST"
    influxdb_client: InfluxConnection = Field(default_factory=InfluxConnection)

    model_config = SettingsConfigDict(
        env_file="config.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

if __name__ == '__main__':
    s = Settings(env="TEST")
    print(s.model_dump_json())