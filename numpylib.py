import numpy as np


print(np.__version__)
array = np.array([1,2])
print(array)
print(type(array))


array = np.array([1,2])
array = array * 2
print(array)


array = np.array('A')
print(array.ndim)

array = np.array(['A','B','C'])
print(array.ndim)

array = np.array([['A','B','C'],
                  ['A','B','C'],
                  ['A','B','C']])
print(array.ndim)

array = np.array([[['A','B','C'],['E','F','G'],['H','I','J']],
                  [['A','B','C'],['E','F','G'],['H','I','J']],
                  [['A','B','C'],['E','F','G'],['H','I','J']]])
print(array.ndim)


array = np.array([[['A','B','C'],['E','F','G'],['H','I','J']],
                  [['A','B','C'],['E','F','G'],['H','I','J']]])
print(array.shape)  # layers,rows,columns
print(array[0,0,0])


array = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
# slicing
# array[start:end:step] end is exclusive

print(array[0:3])
print(array[:,2])


# Scalar arithmetic

array = np.array([1,2,3])
print(array + 1)
print(array - 2)
print(array * 3)
print(array / 4)
print(array ** 5)

# Vectorized math func

array = np.array([1.01,2.5,3.99])
print(np.sqrt(array))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))
print(np.pi)
print(np.pi * array ** 2)

# Element wise 

array1 = np.array([1,2,3])
array2 = np.array([4,5,6])
print(array1 + array2)
print(array1 - array2)
print(array1 * array2)
print(array1 / array2)
print(array1 ** array2)

# Comparison operators

scores = np.array([50,60,70,100])
print(scores == 100)
print(scores <= 60)
print(scores >= 60)


# Broadcasting

array1 = np.array([[1,2,3,4]])
array2 = np.array([[1],[2],[3],[4]])

print(array1.shape)
print(array2.shape)
print(array1 * array2)

array1 = np.array([[1,2,3,4,5,6,7,8,9,10]])
array2 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(array1 * array2)


# Aggregate func

array = np.array([[1,2,3,4,5],
                  [6,7,8,9,10]])
print(np.sum(array))
print(np.mean(array))
print(np.std(array))
print(np.var(array))
print(np.min(array))
print(np.max(array))
print(np.argmin(array))
print(np.argmax(array))
print(np.sum(array,axis=0)) # column sum
print(np.sum(array,axis=1)) # row sum


# Filtering 

ages = np.array([[16,17,18,19,20,14],
                 [24,26,28,39,67,99]])
teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]
print(odds)


# Random nos

rng = np.random.default_rng()
print(rng.integers(low=1,high=101,size=(3,2)))

np.random.seed(seed=1)
print(np.random.uniform(low=-1,high=1,size=(3,2)))

rng = np.random.default_rng()
array = np.array([1,2,3,4,5,6])
rng.shuffle(array)
print(array)

rng = np.random.default_rng()
fruits = np.array(["apple","banana","orange","coconut"])
fruits = rng.choice(fruits,size=(2))
print(fruits)