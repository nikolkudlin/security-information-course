class RepeatedKeyCipher:
    def __init__(self, key: bytes = bytes([0, 0, 0, 0, 0])):
        """Initializes the object with a list of integers between 0 and 255."""
        # WARNING: DON'T EDIT THIS FUNCTION!
        self.key = list(key)

    def encrypt(self, plaintext: str) -> bytes:
        """Encrypts a given plaintext string and returns the ciphertext."""
        plaintextBytes = plaintext.encode('latin-1')
        n = len(self.key)
        m = len(plaintextBytes)
        ciphertext = bytes([(plaintextBytes[i]) ^ (self.key[i % n]) for i in range(m)])
        return ciphertext
        raise NotImplementedError()

    def decrypt(self, ciphertext: bytes) -> str:
        """Decrypts a given ciphertext string and returns the plaintext."""
        plaintextBytes = self.encrypt(ciphertext.decode('latin-1')) #XORing twice with the same key reveals the original message
        return plaintextBytes.decode('latin-1')
        raise NotImplementedError()


class BreakerAssistant:

    def plaintext_score(self, plaintext: str) -> float:
        """Scores a candidate plaintext string, higher means more likely."""
        # Please don't return complex numbers, that would be just annoying.
        
        n = len(plaintext)
        if n == 0:
            return 0.0
         
        mostFrequentLetters = ['e', 't', 'a', 'o', 'i', 'n', 's', 'h', 'r', 'd', 'l', 'c', 'u'] 
        leastFrequentLetters = ['m', 'w', 'f', 'g', 'y', 'p', 'b', 'v', 'k', 'j', 'x', 'q', 'z']
        
        spacesCnt = 0
        lowercaseMostCnt = 0 
        lowercaseleastCnt = 0
        uppercaseCnt = 0
        
        for c in plaintext:
            if c in mostFrequentLetters:
                lowercaseMostCnt += 1       
            elif c in leastFrequentLetters:
                lowercaseleastCnt += 1
            elif 'A' <= c <= 'Z':
                uppercaseCnt += 1   
            elif c == ' ':
                spacesCnt += 1

        score = lowercaseMostCnt/n + spacesCnt/n + 0.5*lowercaseleastCnt/n + 0.5*uppercaseCnt/n
        return score
        raise NotImplementedError()


    def brute_force(self, cipher_text: bytes, key_length: int) -> str:
        """Breaks a Repeated Key Cipher by brute-forcing all keys."""
        maxScore = -1.0
        ret = ''
        for i in range(2**(8*key_length)):
            key = i.to_bytes(key_length, byteorder='big') # Converting int to bytes with length key_length. reference in the documentation
            toCheck = RepeatedKeyCipher(key)
            plaintext = toCheck.decrypt(cipher_text)
            currScore = self.plaintext_score(plaintext)
            if currScore > maxScore :
                maxScore = currScore
                ret = plaintext
        return ret
        raise NotImplementedError()

    def smarter_break(self, cipher_text: bytes, key_length: int) -> str:
        """Breaks a Repeated Key Cipher any way you like."""
        n = key_length
        if key_length >= len(cipher_text): # Avoiding exceptions (But this method won't do well in this case)
            n = len(cipher_text)
        maxScore = [-1.0 for i in range (n)] 
        key = [0 for i in range (n)]
        for j in  range(n):
            for i in range((2**8)):
                key_j = bytes([i])
                toCheck = RepeatedKeyCipher(key_j)
                plaintext = toCheck.decrypt(cipher_text[j::key_length])
                currScore = self.plaintext_score(plaintext)
                if currScore > maxScore[j] :
                    maxScore[j] = currScore
                    key[j] = i
        final = RepeatedKeyCipher(bytes(key))
        return final.decrypt(cipher_text)
        raise NotImplementedError()
