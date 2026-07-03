import pandas as pd
# ================================
# ЗАДАЧИ ПО PANDAS (СТУДЕНТЫ)
# Файл: students.xlsx
# Столбцы:
# id, first_name, last_name, age, gender, group, q1, q2, q3, q4

# q1,q2,q3,q4 - это столбцы которые хранят оценки за четверть

# ================================

# 1. Загрузить Excel файл в DataFrame и вывести первые 10 строк
df = pd.read_excel('students.xlsx')
# print(df.head(10))
# --------------------------------
# 2. Добавить новый столбец avg_score (средний балл q1-q4)
# df['avg_score'] = (df['q1']+df['q2']+df['q3']+df['q4'])/4
df['avg_score'] = df[['q1','q2','q3','q4']].mean(axis=1)
# print(df)
# # --------------------------------
# 3. Вывести студентов, у которых avg_score >= 4.5 (отличники)
df['status'] = ['Отличник' if i >=4.5 else '' for i in df['avg_score']]
# print(df[df['status']=='Отличник'])
# # --------------------------------
# 4. Отфильтровать студентов по группе (например group == "A1")
group_a1 = df[df['group']=='A1']
group_b1 = df[df['group']=='B1']
group_c1 = df[df['group']=='C1']
group_a2 = df[df['group']=='A2']
group_b2 = df[df['group']=='B2']
# print(group_a1,'\n',group_a2,'\n',group_b1,'\n',group_b2,'\n',group_c1)
# # --------------------------------
# # 5. Найти максимальный балл по каждой четверти (q1, q2, q3, q4)
df['max_score'] = df[['q1', 'q2', 'q3', 'q4']].max(axis=1)
# print(df)
# --------------------------------
# # 6. Найти самого младшего студента (min age)
min_age = df[df['age']==min(df['age'])]
# print(min_age)
# # --------------------------------
# 7. Посчитать средний avg_score по каждой группе (groupby group)
avg_score = df.groupby('group')['avg_score'].mean()
# print(avg_score)
# # --------------------------------
# 8. Посчитать количество студентов по полу (gender)
# print(df.groupby('gender')['id'].count())
# # --------------------------------
# 9. Найти сумму всех оценок по каждой четверти (q1-q4)
df['sum_score'] = df['q1']+df['q2']+df['q3']+df['q4']
# print(df[['q1','q2','q3','q4']].sum())   #или так
# print(df)
# # --------------------------------
# 10. Вывести топ-3 студентов в каждой группе по avg_score
df_sorted = df.sort_values(by='avg_score',ascending=False)
top_b1 = df_sorted[df_sorted['group']=='B1'].head(3)
top_c1 = df_sorted[df_sorted['group']=='C1'].head(3)
top_a2 = df_sorted[df_sorted['group']=='A2'].head(3)
top_b2 = df_sorted[df_sorted['group']=='B2'].head(3)
top_a1 = df_sorted[df_sorted['group']=='A1'].head(3)
print(top_b1,'\n',top_b2,'\n',top_a1,'\n',top_a2,'\n',top_c1)
# # # =================================
print(df.sort_values('avg_score',ascending=False).groupby('group').head(3))


print('hello')


def func():
    ...

    