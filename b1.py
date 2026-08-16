import bcrypt

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

password = "Rikkei@123"
hashed_password = hash_password(password)

print(hashed_password)  
print(verify_password("Rikkei@123", hashed_password))  
print(verify_password("Rikkei@456", hashed_password))  

# Không lưu mật khẩu thuần túy (plain text) trong database nhằm tránh nguy cơ lộ toàn bộ thông tin tài khoản người dùng nếu hệ thống bị tấn công. 
# Để ngăn chặn các cuộc tấn công bằng bảng tra cứu sẵn (Rainbow Table), Bcrypt sử dụng cơ chế tạo Salt ngẫu nhiên cho mỗi lần băm, 
# giúp cho cùng một mật khẩu nhưng khi tạo ra các chuỗi hash khác nhau sẽ làm cho các bảng tra cứu trước đó mất hoàn toàn tác dụng.