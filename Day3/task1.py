import numpy as np

#1.creating marks
marks=np.array([
    [70,80,90],
    [60,75,85],
    [88,92,79],
    [55,65,70]
])

#shape,dtyp,size
print("\nmarks array:\n",marks)

print("shape:", marks.shape)
print("dtype:", marks.dtype)
print("size:", marks.size)

#2. slicing
slice_val=marks[:2,-1]
print("slicing:", slice_val)

#3. average
student_avg= np.mean(marks, axis=1)
subject_avg= np.mean(marks, axis=0)

print("student avg : ", student_avg )
print("subject avg :", subject_avg)

#4 broadcasting
broadcast_val= marks *5
print("\nAfter adding 5 grace marks:\n", broadcast_val)

#5 dot
weights=np.array([0.3, 0.3, 0.4])
dot_val=np.dot(marks,weights)
print("\n dot val:",dot_val)

# reshape
arr= np.arange(12)
reshaped_arr= arr.reshape(3, 4)
print("\nreshaped val:\n", reshaped_arr)





