# grade = 85
#
# if grade >= 90:
#     print("A")
# else:
#     if grade >= 80:
#        print("B")
#     else:
#         if grade >= 70:
#             print("C")
#         else:
#             if grade >= 60:
#                 print("D")
#             else:
#                 if grade >= 50:
#                        print("F")
#
# if grade >= 90:
#     print("A")
# elif grade >= 80:
#     print("B")
# elif grade >= 70:
#     print("C")
# elif grade >= 60:
#     print("D")
# else:
#     print("F")
# if grade >= 80:
#     print("well done!")
#
#
# year = 6969
#
# #1600 was a leap year
# #1700 , 1800, 1900 is not a ly
# #2000 was a ly
# #2100,2200, 2300 will not be ly
# #2400 is a ly
# #2096 is a ly
# #2104 is A l 8 y no l
# if year % 4 != 0:
#     print(f"{year} is not a leap year")
# elif year % 400 == 0:
#     print(f"{year} is a leap year")
# elif year % 100 == 0:
#  print(f"{year} is not a leap year")
# else:
#     print(f"{year} is a leap year")
grade = 85

if grade >= 90:
    print("A")
else:
    if grade >= 80:
       print("B")
    else:
        if grade >= 70:
            print("C")
        else:
            if grade >= 60:
                print("D")
            else:
                if grade >= 50:
                       print("F")

if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("D")
else:
    print("F")
if grade >= 80:
    print("well done!")


year = 2400

#1600 was a leap year
#1700 , 1800, 1900 is not a ly
#2000 was a ly
#2100,2200, 2300 will not be ly
#2400 is a ly
#2096 is a ly
#2104 is a l 8 y no l
# if year % 4 != 0:
#     print(f"{year} is not a leap year")
# elif year % 400 == 0:
#     print(f"{year} is a leap year")
# elif year % 100 == 0:
#  print(f"{year} is not a leap year")
# else:
#     print(f"{year} is a leap year")
print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 93 or above")
print("  A-: 90 or above")
print("  B+: 87 or above")
print("  B: 83 or above")
print("  B-: 80 or above")
print("  C+: 77 or above")
print("  C: 73 or above")
print("  C-: 70 or above")
print("  D+: 67 or above")
print("  D: 63 or above")
print("  D-: 60 or above")
print("  F:  well its the only left hint hint else")
print()

if grade >= 93:
    print("A")
elif grade >= 90:
    print("A-")
elif grade >= 87:
    print("B+")
elif grade >= 83:
    print("B")
elif grade >= 80:
    print("B-")
elif grade >= 77:
    print("C+")
elif grade >= 73:
    print("C")
elif grade >= 70:
    print("C-")
elif grade >= 67:
    print("D+")
elif grade >= 63:
    print("D")
elif grade >= 60:
    print("D-")
else:
    print("F")


# do not use nesting.  use if/elif/else


print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()
is_raining = False
snowing = True
temperature = int(input("Enter the temperature: "))
if temperature >= 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
elif temperature <= 32 or snowing == True:
        print("Wear a heavy coat and boots!")
else:
    print("Dress comfortably!")