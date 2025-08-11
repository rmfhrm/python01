import numpy as np

# 가상의 기울기 a와 절편 b를 정하기
fake_a = 3
fake_b = 76

# 공부한 시간 x, 실제 성적 y\
x = np.array([2,4,6,8])
y = np.array([81,93,91,97])

# 평균 제곱 오차 구하기
def predict(x):
    return fake_a * x + fake_b
predict_result = []

for i in range(len(x)):
    predict_result.append(predict(x[i]))
    print("공부할시간 =%.f, 실제점수%.f, 예측점수: %.f" % (x[i], y[i], predict(x[i])))

n = len(x)
def mse(y, y_pred):
    return (1/n) * sum((y- y_pred)**2)

print("평균 제곱 오차: "+ str(mse(y, predict_result)))

# mse로 평균 제곱 오차 값 구하기
n = len(x)
def mse(y, y_ pred):
    return(1/n)* sum((y- y_pred)**2)

print("평균 제곱 오차: " + str(mse(y, predict_result)))