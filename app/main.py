from fastapi import FastAPI
from .database import engine
from . import models
from .routers import post,user,auth,vote # हमारे रूटर को इम्पोर्ट किया
from fastapi.middleware.cors import CORSMiddleware


# डेटाबेस में ऑटोमैटिक टेबल बनाने के लिए
# models.Base.metadata.create_all(bind=engine)

app = FastAPI(
     title="My API Documentation",
    # यहाँ Swagger UI के पैरामीटर्स को कस्टमाइज़ करें
    swagger_ui_parameters={"deepLinking": False}
)


origins = ["*"]  # सभी वेबसाइट्स को अनुमति देने के लिए, आप इसे अपनी आवश्यकताओं के अनुसार सीमित कर सकते हैं, जैसे: ["http://localhost:3000", "https://yourdomain.com"]

# 2. ऐप में CORSMiddleware को जोड़ें
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # केवल इन वेबसाइट्स को अनुमति दें
    allow_credentials=True,           # कुकीज़ और ऑथेंटिकेशन टोकन्स को अनुमति देने के लिए
    allow_methods=["*"],              # सभी HTTP Methods (GET, POST, PUT, DELETE) को अनुमति दें
    allow_headers=["*"],              # सभी HTTP Headers को अनुमति दें
)



# 2. रूटर को ऐप के साथ जोड़ें (Include Router)
app.include_router(user.router)
app.include_router(post.router)
app.include_router(auth.router)
app.include_router(vote.router)