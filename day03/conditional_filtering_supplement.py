# 1007.2.ipynb의 전처리 셀을 실행해 df_cleaned를 만든 후 이어서 실행하는 추가 실습입니다.
# 원본 1007.2 (2).ipynb에서 기존 저장소에 없는 뒷부분만 분리했습니다.
# 조건부 데이터 필터링
print ("====== loc 및 iloc를 활용한 조건부 데이터 추출========") # loc 과 iloc 의 기능은 동일한데  #문자열ex age>30 // #정수 인덱스 [0:5]

over_30_female = df_cleaned.loc[(df_cleaned['age']>= 30) & (df_cleaned['sex'] == 'female'),
                                ['pclass','age','sex','survived']]
print("30세 이상 여성 승객 상위 5명 :")
print(over_30_female.head())

print("[iloc 예시] 0~ 4번째 행의 0~3번째 열 추출 :")
print(df_cleaned.iloc[0:5, 0:4])
df_vip = df_cleaned.loc[(df_cleaned['fare']>=50) & (df_cleaned['pclass'] == 1),['fare','pclass','survived']]
print("총인원수 : ",len(df_vip))
print("생존율 : ", df_vip['survived'].mean()*100)
df_vip


