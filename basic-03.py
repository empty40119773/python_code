import math 

print ( "1" + ".."*10 )                         # 可以直接印出 1 ..........
name = "王大明"                         
score = 80
print (type(name))                              # <class 'str'>
print (type(score))                             # <class 'int'>
print (name + "的成績為" + str(score))           # 字串與數字相加需先將數字轉為字串
print ( name , score )                          # 字串與數字相加可用逗號隔開,間隔自動加上空格、結尾換行
print ( "test" )
print ( name , score , sep ="&" , end = " " )   # 中間間隔改用"&"符號 結尾空格
print ( "test2" )
print ( name , score , sep = "&" , end = "\n" ) # 結尾換行
print ( "test3" )

# 參數格式化 : % 
# %s = str 字串
# %d = int 數字
# %f = float 浮點數
# %c = char 字元
print ( "2" + ".." * 10 )
print ( "%s的成績是%d" % ( name , score ) )
print ( "PI = %f" % ( math.pi ) )
print ( "PI = %10.3f" % ( math.pi ) )          # 總長10,小數3,'.'也算 
print ( "PI = %6.0f" % ( math.pi ) )           # 總長6,小數0
print ( "PI = %.3f" % ( math.pi ) )            # 小數點3

# 參數格式化 : format -> {}
print ( "3" + ".." * 10 )
print ( "{}的成績是{}".format ( name , score ) )
print ( "PI = {}".format ( math.pi ) )
print ( "PI = {:10.3f}".format ( math.pi ) )
print ( "PI = {:6.0f}".format ( math.pi ) )
print ( "PI = {:.3f}".format ( math.pi ) )

# f-string python 3.6以後
print ( "4" + ".." * 10 )
print ( f"{name}的成績為{score}" )
print ( f"PI = {math.pi} ")
print ( f"PI = {math.pi:10.3f}" )
print ( f"PI = {math.pi:6.0f}" )
print ( f"PI = {math.pi:.3f}" )

