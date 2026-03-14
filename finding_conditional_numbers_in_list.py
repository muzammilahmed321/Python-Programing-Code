#finding any number from list based on condition
numbers=[2,-4,5,-6,10]
grades =[90,56,78,45,67,89,34,23,12,100,67]
positive_numbers=[num for num in numbers if num>=0]
negitive_numbers=[num for num in numbers if num<=0]
even_numbers=[num for num in numbers if num%2==0]
odd_numbers=[num for num in numbers if num%2==1]
passing_grade=[grade for grade in grades if grade>=60] 
print(negitive_numbers)
print(positive_numbers)
print(even_numbers)
print(odd_numbers)
print(passing_grade)