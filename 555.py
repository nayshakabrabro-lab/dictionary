test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
print("Dictionary:", test_dict)
key = input("Enter the value you want to check the frequency of: ")
if key in test_dict:
    print("Frequency of", key, "=", test_dict[key])
else:
    print("Value not found in the dictionary.")