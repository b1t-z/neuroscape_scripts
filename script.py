import binascii
import re

words = set()
# enhanced this dictionary:
# https://github.com/dolph/dictionary/blob/master/popular.txt
# with unique words from all neuroscape card titles
with open("dictionaries/popular.txt", "r") as f:
   words = set(f.read().split())

def load_input(input, separator):
   output_arr = []
   with open(input, 'r') as f:
      for line in f.readlines():
         output_arr.append(line.rstrip().split(separator))
   return output_arr

def translate_ascii(input, acceptable_unknown):
   output_arr = []
   for row in input:
      ascii_row = []
      for col in row:
         unknown = col.count("X")
         if unknown == 0:
            ascii_row.append(translate_byte(col))
         elif unknown > acceptable_unknown:
            ascii_row.append(None)
         else:
            variants = translate_byte(col, unknown)
            ascii_row.append(variants)
      
      # flatten out the rows so the output_arr is in this form:
      # [['h'], ['e'], ['l'], ['l', 'd'], ['o'], [' '], ['w'], None, ['r'], ['l'], ['d'], ['!']]
      output_arr += ascii_row
   return output_arr

def translate_byte(byte_str, unknown=0, lowest_ascii=32, highest_ascii=126):
   # this how we know to stop recursion, there are no more unknown bits in the byte_str
   if unknown == 0:
      # clean up the quoted-printable encoding so we can generate the regex properly
      if byte_str == '00100000': #'=20'
         return [" "]
      if byte_str == '00101110': #'=2E'
         return ["."]
      if byte_str == '00111101': #'=3D'
         return ["="]

      byte_int = int(byte_str, 2)
      # assuming there will be no special characters (ex NUL)
      # so we restrict the set of valid ascii that we'll translate
      if byte_int >= lowest_ascii and byte_int <= highest_ascii:
         # since we got a valid intro string, we're assuming all bytes are big-endian
         byte = byte_int.to_bytes(1, byteorder='big')
         return [binascii.b2a_qp(byte).decode()]
      return [""]
   else:
      variants = []
      # this is the recursive loop, to iterate through all possible combinations of 0's and 1's
      # for each unknown index to get the potential ascii values of each byte
      variants += translate_byte(byte_str.replace("X","1",1), unknown-1)
      variants += translate_byte(byte_str.replace("X","0",1), unknown-1)
      return [variant for variant in variants if variant]

def words_per_position(input):
   all_matching_words = [{}] * (len(input)+1)
   for i in range(0,len(all_matching_words)):
      all_matching_words[i] = [{}] * len(input)

   # at each index, get all possible words that can fit the binary information
   # we have between the current index and the rest of the string we're solving for
   # working from the longest words to the shortest
   for start in range(0,len(input)):
      for stop in range(len(input),start,-1):
         # this regex is how we ensure each word returned is valid for this index and known ascii values
         # over all indices it will cover
         regex = regex_builder(input[start:stop])
         r = re.compile(regex)
         matching_words = list(filter(r.match, words))
         if matching_words:
            word_length = stop-start
            cur_words = list(all_matching_words[start][word_length])
            cur_words.append(matching_words)
            all_matching_words[start][word_length] = cur_words

   for i in range(0,len(input)):
      # only include words that were found, stripping out None values
      cleaned_list = [x for x in all_matching_words[i] if x or x == " "]
      all_matching_words[i] = cleaned_list
   
   print("-----------------------------------------------------")
   with open("output.txt", "a") as o:
      for index in range(0,len(all_matching_words)-1):
         o.write(f"----------{index}----------\n")
         for items in all_matching_words[index]:
            o.write(",".join(items[0]) + "\n")

def regex_builder(raw):
   # generates word bounded regexes, escaping some common special characters
   # ^he[ld]l.$
   regex = "^"
   for element in raw:
      if element is None:
         regex += "."
      elif len(element) == 1:
         if element[0] == ".":
            regex += "\\."
         else:
            regex += element[0]
      else:
         element = ["\\." if x=="." else x for x in element] 
         regex += f"[{"".join(element)}]"
         if "\\" in regex:
            regex = regex.replace("\\","\\\\")
         
         if "-" in regex:
            regex = regex.replace("-", "\\-")
   regex += "$"
   return regex

def main():
   # load in the binary to be translated with what character separates each byte
   binary = load_input("firestarter.txt", "\t")
   print(binary)
   
   # translate the binary into the potential ascii matches, configuring the amount of unknown bits allowed
   ascii = translate_ascii(binary, acceptable_unknown=5)
   print(ascii)

   # based on the possible ascii matches per index, generate a regex to find
   # all possible valid words that could fit at that index using the dictionary we built
   words_per_position(ascii)
   print("see output.txt file for any results")

if __name__ == "__main__":
    main()