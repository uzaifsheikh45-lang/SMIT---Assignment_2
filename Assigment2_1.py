# 1) count method is used to count the letters / numbers etc from different data types. 
# Write your own code to count the letters/numbers from the string.
word_count = input("Enter any letter for word count: ")
count = 0
for letter in word_count:
    count += 1
    print(letter)
print(count)




# 2) Research the leap year logic and how you can write the Python program for that.
year = int(input("Enter any year for check leap year: "))
if year%4 == 0:
    if year%100 == 0:
        if year%400 == 0:
            print(f"{year} is a leap year")
        else:
            print(f"{year} is not a leap year")
    else:
        print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")