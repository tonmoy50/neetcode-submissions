class Solution:

    def encode(self, strs: List[str]) -> str:
        c_sep = '0'
        s_sep = '_'
        
        encoded_str = ""
        for word in strs:
            for letter in word:
                encoded_str += letter
                encoded_str += c_sep
            encoded_str += s_sep
        # print(encoded_str)
        return encoded_str


    def decode(self, s: str) -> List[str]:
        c_sep = '0'
        s_sep = '_'
        decoded_list = list()

        if s == s_sep:
            return [""]
        else:
            word = []
            for i in s:
                if i == s_sep:
                    temp = "".join(ltr for ltr in word if ltr != c_sep)
                    decoded_list.append(temp)
                    word = []
                else:
                    word.append(i)
        # print(decoded_list)
        return decoded_list
