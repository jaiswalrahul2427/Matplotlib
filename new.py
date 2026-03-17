import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import pandas as pd
# img=Image.open(r'/clean_water.jpg')
# # print(img.size)

arr=np.array([1,2,3])
print(arr)
#access the csv
data=pd.read_csv("mtcars2.csv")
print(data)

#access the img or load the img
img=Image.open('man.avif')
arr=np.array(img)
print(arr.shape)
plt.imshow(img)
plt.show()

#dic making
a={'py':100,'a':200,'on':500}
b=pd.Series(a,index=['a','b','c'],dtype=float)
print(b)

#data frame
#it is two dimensional data
#pd.DataFrame([data,index,colums,dtype])

data=pd.DataFrame([[1,'shubham','DSA'],[2,"aman",'c++'],[3,"aman",'c++']],index=['a','b','c'],columns=['s.n','name','Cou'])
data1=pd.DataFrame(["Rahul","Anil","aman"])
print(data1)
print(data)

#data series in pandas
data2={'pictures':['img1','img2','img3'],'Rating':[1,2,3]}
print(pd.DataFrame(data2,index=['first','Second','third']))
