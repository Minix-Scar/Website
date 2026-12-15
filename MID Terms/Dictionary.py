#studentInfo = {}
#studentInfo["name"] = "John Doe"


#print(studentInfo)

# carInfo = {"model" : "Subaru",
 #          "Color" : "Red",
   #        "HP": 300,
      #     "mileage": 300}

#print(len(carInfo))


# carInfo = {"model" : "Subaru",
   #        "Color" : "Red",
   #        "HP": 400,
    #       "mileage": 300,
     #      "Mileage": 500}

#print(carInfo)
# This one replaces the previous mileage key with the new one, so it will only count as one key in the dictionary.

#carInfo["make"] = "BMW"
# This adds a new key to the dictionary called "make" with the value of "BMW"

#carInfo = {"model" : "Subaru",
        #  "Color" : "Red",
       #    "HP": 400,
       #    "mileage": 300,
       #    "Mileage": 500}

#info = {"type": "Gas"}
#carInfo.update(info)
#print(carInfo)

# This will update the dictionary with the new key-value pairs from the info dictionary.
# If any keys already exist in carInfo, their values will be updated with the values from info.



#Time to Remove a key from the dictionary
#carInfo = {"model" : "Subaru",
#           "Color" : "Red",
 #          "HP": 400,
  #         "mileage": 300,
   #        "Mileage": 500}

#carInfo.pop("Color")
#print(carInfo)

# TO detect all keys in a dictionary, you can use a for loop to iterate through the dictionary and print each key. 
# Here's an example:
carInfo = {"model" : "Subaru",
             "Color" : "Red",
             "HP": 400,
             "mileage": 300,
             "Mileage": 500}
for key in carInfo:
    print(key)

# The same goes for values.

#carInfo = {"model" : "Subaru",
#             "Color" : "Red",
 #            "HP": 400,
#             "mileage": 300,
#             "Mileage": 500}
#for value in carInfo.values():
   # print(value)


#carInfo = {"model" : "Subaru",
#             "Color" : "Red",
#             "HP": 400,
#             "mileage": 300,
#             "Mileage": 500}
#for i in range(len(carInfo)):
    #print(carInfo[i])
    # THis does not work because dictionaries are not indexed by numbers, they are indexed by keys. 
    # You can access the values of a dictionary using the keys, 
    # but you cannot access them using an index like you would with a list.

s = "Harry Osborn"
words = s.split()
info = {}
info["name"] = words[0]
info["last_name"] = words[1]
print(words)

# This is how to split a string into a list of words and then create a dictionary with the first and last name as keys.

# what happens is here is that the string "Harry Osborn" is split into a list of words using the split() method,
# which splits the string at each space.
# then the first word (the first name) is assigned to the key "name" in the info dictionary, 
# and the second word (the last name) is assigned to the key "last_name" in the info dictionary.

# New: How to find the frequency of each word in a string and store it in a dictionary Using count.
s = "Harry Osborn and Jeff Bezos are cool"
list = s.split()
word_count = {}
for word in list:
    word.count(word)
    word_count[word] = list.count(word)

print(word_count)
#How this works is that the string "Harry Osborn and Jeff Bezos are cool" is split into a list of words using the split() method, 
# which splits the string at each space.
# then a for loop is used to iterate through the list of words, and for each word,
# the count() method is used to count the number of times that word appears in the list.





# Now without the count method, lets try it!!!
s = "Harry Osborn and Jeff Bezos are cool"
list = s.split()
word_count = {}
for word in list:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

#How to count Vowels in a string and store it in a dictionary!!!
# s = "Whos gonna pay for my elephant suit and my red lamborghini"
# list = s.split()
# Intro = {}
# vowel = "aeiouAEIOU"
# for word in list:
#     count = 0
#     for letter in word:
#         if letter in vowel:
#             count += 1
#     if word not in Intro:
#         Intro[word] = count
# print(Intro)

#Num List
# num = [1, 23, 3, 24, 52, 4, 65, 21, 4]
# num_dict = {}
# for number in num:
#     if number not in num_dict:
#         num_dict[number] = 1
#     else:
#         num_dict[number] += 1

# max = 0
# for keys in num_dict.keys():
#     if num_dict[keys] > max:
#         max = num_dict[keys]
# print(f"Maximum frequency: {max:num_dict[max]}")



x = [('wabbit', 1), ('rabbit', 2),
                   ('rabbit', 3), ('wobbit', 4)]
Processing = {}
for item in x:
    word = item[0]
    occurence = item[1]
    if word not in Processing:
        Processing[word] = [occurence]
    else:
        Processing[word].append(occurence)
print(Processing)


y = {"a": 1, "b": 2,
     "c": 3, "d": 4,
     "e": 5}

Scores