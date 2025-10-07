from typing import *


def main()->int:
    #defining the file
    the_file:IO[str] = None

    try:
        the_file = open(file="input.txt", mode="r", encoding="utf-8")
    except FileNotFoundError:
        print("the input.txt is missing!")

    #reading the file content
    file_content:str = the_file.read()

    #stripping file content of white space
    file_content = file_content.strip()

    #closing the file and freeing its memory
    the_file.close()
    del the_file

    #defing the letter frequency map
    letter_frequency:Dict[str, int] = dict()

    # defing the totoal letter count
    letter_count: int = file_content.__len__()

    #counting all the letters frequency
    letter:str
    for letter in file_content:
        letter = letter.upper()
        #adding the letter to map if it does not exist
        if letter not in letter_frequency:

            #skip it if is not a letter
            if letter.isalpha() == False:
                continue

            letter_frequency[letter] = 0

        #counting the letter frequency
        letter_frequency[letter] += 1
        #incrementing the letter count
        letter_count += 1
    #freeing memory
    del letter


    histogram_max_bar_length:int = 100

    #definging the types of for loop's vars
    letter:str
    frequency:int
    proportion:float
    bar_length:Union[int, float]

    #drawing the histogram
    for letter, frequency in letter_frequency.items():
        proportion = frequency / letter_count
        bar_length = (proportion * histogram_max_bar_length)
        bar_length = round(bar_length)
        print(letter, end="|")
        print("*"*bar_length, end="\n")

    #freeing memory of for loop's variable
    del letter
    del frequency
    del proportion
    del bar_length

    #freeing memory
    del file_content
    del letter_count



if __name__ == "__main__":
    main()