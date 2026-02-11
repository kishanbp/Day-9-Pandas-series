import pandas as pd
usernames = pd.Series([' Alice ', 'bOB', ' Charlie_Data ', 'daisy'])
#convert to lowercase
cleaned_usernames = usernames.str.strip().str.lower()

#which names contain 'a'
contains_a = cleaned_usernames.str.contains('a')

print("Cleaned Usernames:")
print(cleaned_usernames)

print("\nContains letter 'a':")
print(contains_a)
