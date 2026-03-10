#python版本：3.10.11
import numpy as np
import matplotlib.pyplot as plt

# 读取数据
data = np.loadtxt(r'C:\Users\admin\Desktop\earth\prem.txt')

# 按列访问
depth = data[:, 0]
Vp = data[:, 2]
Vs = data[:, 3]
density = data[:, 4]
Qu = data[:, 5]
Qk = data[:, 6]

#查找1200km以内的数据
depth_1200 = depth[depth <= 1200]
Vp_1200 = Vp[depth <= 1200]
Vs_1200 = Vs[depth <= 1200]
density_1200 = density[depth <= 1200]
Qu_1200 = Qu[depth <= 1200]
Qk_1200 = Qk[depth <= 1200]

#画图6371km
fig1, ax = plt.subplots(2, 2, layout="constrained")
#左上，速度图像
ax[0, 0].plot(depth, Vp, label="Vp")
ax[0, 0].plot(depth, Vs, label="Vs")
ax[0, 0].set_ylabel("Velocity")
ax[0, 0].legend()
#右上，密度图像
ax[0, 1].plot(depth, density)
ax[0, 1].set_ylabel("Density")
#左下，Qu图像
ax[1, 0].plot(depth, Qu)
ax[1, 0].set_ylabel("Qu")
#右下，Qk图像
ax[1, 1].plot(depth, Qk)
ax[1, 1].set_ylabel("Qk")
fig1.savefig("6371km_version.png")
plt.show()

#画图1200km
fig2, ax = plt.subplots(2, 2, layout="constrained")
#左上，速度图像
ax[0, 0].plot(depth_1200, Vp_1200, label="Vp")
ax[0, 0].plot(depth_1200, Vs_1200, label="Vs")
ax[0, 0].set_ylabel("Velocity")
ax[0, 0].legend()
#右上，密度图像
ax[0, 1].plot(depth_1200, density_1200)
ax[0, 1].set_ylabel("Density")
#左下，Qu图像
ax[1, 0].plot(depth_1200, Qu_1200)
ax[1, 0].set_ylabel("Qu")
#右下，Qk图像
ax[1, 1].plot(depth_1200, Qk_1200)
ax[1, 1].set_ylabel("Qk")
fig2.savefig("1200km_version.png")
plt.show()
