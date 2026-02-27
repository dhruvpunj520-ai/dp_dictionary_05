string=input("Enter a string: ")
freq_dict={}
for ch in string:
    if ch in freq_dict:
        freq_dict[ch]+=1
    else:
        freq_dict[ch]=1
print("\nFrequency Distribution Dictionary: ",freq_dict)        
