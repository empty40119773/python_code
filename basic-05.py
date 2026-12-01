# 宣告
print ("..........1..........")
list_data = [ 'abcd' , 786 , 2.23 , 'john' , 70.2 , True , 786 ]
print (list_data)            # 印出整個串列
tinylist = [ 123 , 'joe' ]
print ( tinylist)            # 印出整個串列
print (list_data[0])         # 取出第0個元素
print (list_data[1:4])       # 取出第1~3個元素
print (list_data[2:])        # 取出第2到最後一個元素
print (list_data*2)          # 重複串列
print (list_data + tinylist) # 串聯兩個串列


print ("..........2..........")
# 更新 update
list_data [2] = "aaaa"
print (list_data)            

# 刪除 delete
del list_data [ 1 ]          # 刪除第1個元素
print (list_data)

# 新增 append
list_data.append("dddd")     # 從末尾新增元素
print (list_data)                        

# 插入 insert
list_data.insert( 2 , "eeee") # 在第2個位置插入元素
print (list_data)                        

# 走訪串列 , 顯示每個元素
print ( list_data [ 2 ] )
for e in list_data :          
    print ( e )

# 取得串列長度
print ( len ( list_data ) )          

# 計算串列中有幾個 786
print ( f"count for 786 :{list_data.count(786) } " )   
