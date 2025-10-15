import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

data = pd.read_csv('students_data.csv')

X = data[['weight']]  
y = data['height']    


model = LinearRegression()

model.fit(X, y)

print(f"Hệ số (slope): {model.coef_[0]}")
print(f"Hệ số chặn (intercept): {model.intercept_}")

plt.scatter(X, y, color='blue', label='Dữ liệu thực tế')

plt.plot(X, model.predict(X), color='red', label='Đường hồi quy')

plt.xlabel('Cân nặng (kg)')
plt.ylabel('Chiều cao (cm)')
plt.title('Linear Regression: Cân nặng vs Chiều cao')


plt.legend()


plt.grid(True)

plt.show()

















# # Dự đoán chiều cao của một sinh viên có cân nặng là 68kg
# # Biến weight_input phải là một list lồng (2D) vì model dự đoán cần dạng ma trận
# weight_input = [[68]]

# # Sử dụng mô hình để dự đoán chiều cao tương ứng với cân nặng 68kg
# predicted_height = model.predict(weight_input)

# # In ra kết quả dự đoán với định dạng làm tròn 2 chữ số sau dấu phẩy
# print(f"Dự đoán chiều cao cho sinh viên 68kg: {predicted_height[0]:.2f} cm")