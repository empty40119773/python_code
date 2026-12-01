ch_data = input ( "請輸入國文成績 : " )
math_data = input ( "請輸入數學成績 : " )
eng_data = input ( "請輸入英文成績 : " )
print ( f"國文 : { ch_data } , 數學 : { math_data } , 英文 : { eng_data } " )
print ( type ( ch_data ) , type ( math_data ) , type ( eng_data ) )

sum = ch_data + math_data + eng_data  # 會變成字串相加

print ( f"加總成績 : { int ( ch_data ) + int ( math_data ) + int ( eng_data ) } " )
print ( f"平均成績 : { ( int ( ch_data ) + int ( math_data ) + int ( eng_data ) ) / 3 } " )

