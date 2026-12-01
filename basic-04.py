str1= "Hello World"
print (str1)
print (str1[0])          # 取出第0個字元
print (str1[0:5])        # 取出第0~4個字元 
print (str1[6:])         # 取出第6個字元到最後
print (str1*2)
print ( f"Length of str1 = {len(str1)} ")

# 走訪字串 for in 
for letter in str1 :
    print ( f"Letter = {letter}" )
