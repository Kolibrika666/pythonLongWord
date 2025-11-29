def findLongWord(string):
    symbols = '"0123456789#$%&"()*+,-./:;<=>?@[\]^_`{|}~!'
    normalStr = ''.join(char for char in string if char not in symbols)
    return normalStr

def test():
    print(findLongWord('Съёшь ещё этих мягких булок11, сегодня хороший день!'))
test();