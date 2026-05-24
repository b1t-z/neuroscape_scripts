import re

words = set()
with open("dictionaries/popular.txt", "r") as f:
   words = set(f.read().split())

def find_max_word_length(dictionary):
  max_word_length = 0
  for word in dictionary:
    if len(word) > max_word_length:
        max_word_length = len(word)
  return max_word_length

def regex_builder(raw):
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

max_word_length = 15
min_word_length = 1
def translate_words(input, aggregator):
   if len(input) == 0:
      return aggregator
   
   sentences = []
   for x in range(min_word_length,max_word_length+1):
      if len(input) < x:
         continue
      regex = regex_builder(input[:x])
      if len(regex) == 3 \
         and regex == "^.$":
         regex = "^[ai]$"

      matches = []
      for word in words:
         if word in aggregator:
            continue

         if re.search(regex, word):
            length = len(aggregator)
            if length > 1:
               if "".join(aggregator[length-1]).join(aggregator[length-2]) == "  " \
                  and " " in word:
                  continue
            if length > 0:
               last = aggregator[length-1]
               if "." in word and (last == "." or last == "!") \
                  or "!" in word and (last == "!" or last == "."):
                  continue

            matches.append(word)
            if len(input) > len(word) and (len(input)-len(word)) != 1:
               lookahead = input[len(word)]
               if lookahead == None or " " in lookahead:
                  matches.append(word + " ")

      for word in matches:
         sentences = translate_words(input[len(word):], aggregator + [word])
         if sentences:
            with open("output.txt", "a") as o:
               o.write(f"{sentences}")
               o.write("\n")