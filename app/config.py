from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # 1. उन सभी वेरिएबल्स को डिफाइन करें जो .env में हैं (टाइप हिंट्स के साथ)
    DB_HOST: str
    DB_PORT: int  # Pydantic इसे अपने आप स्ट्रिंग से नंबर में बदल देगा
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # 2. Pydantic को बताना कि डेटा कहाँ से उठाना है
    model_config = SettingsConfigDict(env_file=".env")

# इसका एक ऑब्जेक्ट बना लें जिसे हम पूरे प्रोजेक्ट में इम्पोर्ट करेंगे
settings = Settings()