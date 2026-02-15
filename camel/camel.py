camelCase = input("camelCase: ")
snake_case = ' '
for i in camelCase:
    if i.isupper():
        snake_case = snake_case+'_'
    snake_case = snake_case + i.lower()
snake_case = snake_case.strip()
if snake_case[0] == '_':
    snake_case = snake_case[1:]
print("snake_case: "+snake_case)