# 字典

# 建立
dict1 = { 'name' : 'Alice' , 'age' : 25 , 'dept' : 'IT' , 'city' : 'New York' }
print (dict1)                           # 輸出完整字典
print (dict1['name'])                   # 輸出字典中鍵為'name'的值
print (dict1['age'])                    # 輸出字典中鍵為'age'的值

#再新增
dict1[ 'one' ] = 'this is one'
print (dict1) 

dict2 = { }
dict2 [ 'one' ] = 'one'
dict2 [ 2 ] = 'two'
print ( dict2 ) 

# 取值
print ( dict1 [ 'name' ] )
print ( dict2 [ 'one' ] )
print ( dict1.get ( 'sample' ) )        # 取值方式2 ,若鍵不存在則回傳None 不會跳錯
print ( dict1.get ( 'sample' , 'no' ) ) # 取值方式2 ,若鍵不存在則回傳No 不會跳錯

# 修改
dict1['name'] = 'Bill'
print (dict1)

# 刪除
del dict1['name']                       #刪除鍵為'name'的項目
print (dict1)

# 1.使用key產生value
for key in dict1 :
    #print ( key )
    print ( f"{key} : {dict1 [ key ] } " )
# 2.使用items()方法取得鍵值對
for item in dict1.items ( ) :
    #print ( item )
    print ( f"{item [ 0 ] } : { item [ 1 ] } " )
# 2-1.或另一種方式使用items()方法取得鍵值對
for key , value in dict1.items ( ) :
    print ( f"{key} : {value} " )