import pandas

#make dict

data = pandas.read_csv("nato_phonetic_alphabet.csv")
df = pandas.DataFrame(data)
new_dict = {row.letter:row.code for (index,row) in df.iterrows()}


#function
def generate_phonetic():
    word = input("Enter a word: ").upper()
    new_list= [char for char in word]

    try:
        result = [new_dict[letter] for letter in new_list]
    except:
        print("Only letters in the current english alphabet.")
        generate_phonetic()
    else:
        print(result)

#call function

generate_phonetic()
