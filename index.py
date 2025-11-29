def findLongWord(string):
    symbols = '"0123456789#$%&"()*+,-./:;<=>?@[\]^_`{|}~!'
    normalStr = ''.join(char for char in string if char not in symbols) # Удаляем символы и цифры
    words = normalStr.split() # Разбиваем строку на слова
    return words

def test():
    print(findLongWord('Съёшь ещё этих мягких булок11, сегодня хороший день!'))
test();