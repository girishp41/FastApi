#from passlib.context import CryptContext

# passlib को बताना कि हम bcrypt एल्गोरिदम का उपयोग करना चाहते हैं
#pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#def hash_password(password: str):
 #   return pwd_context.hash(password)


import bcrypt

def hash_password(password: str) -> str:
    # Convert string to bytes, generate a salt, and hash
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Check if the plain password matches the stored hash
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )