class Solution:

    def encode(self, strs: List[str]) -> str:
        #for loop to go through each word in list

        encoded_str = []

        for word in strs:

            encoded_str.append(str(len(word)))

            encoded_str.append('#')

            encoded_str.append(word)

        result = ''.join(encoded_str)

        return result

        

    def decode(self, s: str) -> List[str]:
        #for loop to go through and find the number, skip # and count out the letter
        decoded = []
        curr = 0

        while curr < len(s):
            tag = curr

            while s[tag] != '#':
                tag += 1
            length = int(s[curr:tag])

            decoded.append(s[tag + 1 : tag + 1 + length])

            curr = tag + 1 + length
        return decoded


    








