lst = [1, 3, 13, 4, 40, 9, -3, 9, -8,
       1, 3, 13, 4, 40, 9, -3, 9, -8,
       10, 30, 12, 4, 40, 9, -3, 9, -8]

# for i in lst:
#     if i < 0:
#         print("Negative found");
#         break;
#     else:
#         print("No negative found");

if any( n < 0 for n in lst):
    print("Negative found");
else:
    print("No negative found")