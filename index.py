def findLongWord(string):
    symbols = '"0123456789#$%&"()*+,-./:;<=>?@[\]^_`{|}~!';
    normalStr = ''.join(char for char in string if char not in symbols); # Удаляем символы и цифры
    words = normalStr.split(); # Разбиваем строку на слова
    longestWord = max(words, key=len); #возвращает наибольшее значение элемента
    return longestWord;

def test():
    print(findLongWord('Съёшь ещё этих мягких булок11, сегодняяяяя хороший день!'));
test();