import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('students_data.csv')

x = data['weight'].tolist()  
y = data['height'].tolist()  
N = len(x)  


sum_x = sum(x)
sum_y = sum(y)
sum_x2 = sum([xi**2 for xi in x])
sum_xy = sum([x[i] * y[i] for i in range(N)])


m = (N * sum_xy - sum_x * sum_y) / (N * sum_x2 - sum_x**2)
b = (sum_y - m * sum_x) / N

print(f"Hệ số góc (m*): {m}")
print(f"Hệ số chặn (b*): {b}")


plt.scatter(x, y, color='blue', label='Dữ liệu thực tế')


y_predicted = [m * xi + b for xi in x]

plt.plot(x, y_predicted, color='red', label='Đường hồi quy')

# Gắn nhãn, tiêu đề
plt.xlabel('Cân nặng (kg)')
plt.ylabel('Chiều cao (cm)')
plt.title('Hồi quy tuyến tính thủ công: Cân nặng vs Chiều cao')
plt.legend()
plt.grid(True)
plt.show()
