# Neuroscape Firestarter Binary Word Guesser

## Pseudocode
- builds an object representation of the potential characters at each index
- then recursively takes the full set of characters remaining and requirements per index, down to a single character
- lookup step find word that matches requirements 
  - start with dictionary, loaded in memory if I can, otherwise we'll need expensive file lookup or local database, index on word size either in db, specific files with size in title, two dimensional array or different objects per word size. I like different objects/arrays because of O(1) lookup speed, especially in memory
  - could include custom keywords from lore and card text, DO NOT load lore or card text into llms directly, only sanitized keywords if I need to do that path
  - swap out for llm if dictionary doesn't work
- recurses again for each valid word (possibly add human check here, if using llm) passing in the constructed string and remaining characters
  - end state is no more characters remaining
  - invalidate sentences that have no valid end word that covers remaining characters, output in discard file for review
- then spits out potential sentences that we can review, a lot will be nonsense

## resources used

Max length = 31
https://github.com/dwyl/english-words/blob/master/read_english_dictionary.py


Max length = 20
https://github.com/dolph/dictionary/blob/master/popular.txt

removing: 
uncharacteristically
counterproductive
indistinguishable
misinterpretation
extraterrestrials
institutionalized
conversationalist
misunderstandings

misunderstanding
constitutionally
overcompensating
extracurriculars
irresponsibility
disproportionate
hyperventilating
anesthesiologist
responsibilities
uncharacteristic
autobiographical
miscommunication
extraterrestrial
incomprehensible
environmentalist
unconstitutional
