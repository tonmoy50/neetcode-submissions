class Solution:
    def encode(self, strs: List[str]) -> str:
        ltr_sep = '0'
        space_sep = '1'
        empty = "22"
        encoded_str = ""

        for word in strs:
            for ltr in word:
                if ltr == "":
                    encoded_str += empty
                else:
                    encoded_str += ltr + ltr_sep
            encoded_str += space_sep
        
        # print(encoded_str)
        return encoded_str


    def decode(self, s: str) -> List[str]:
        print(s)
        ltr_sep = '0'
        space_sep = '1'
        empty = "22"
        chunks = list()
        decoded_list = list()
        i = 0
        while i < len(s):
            if s[i] == '1':
                decoded_list.append("".join([pair[0] for pair in chunks]))
                chunks = list()
                i += 1
            else:
                if s[i:i+2] == empty:
                    chunks.append("")
                else:
                    chunks.append(s[i:i+2])
                i += 2
        # print(chunks)
        # decoded_list.append("".join([pair[1] for pair in chunks]))
        return decoded_list